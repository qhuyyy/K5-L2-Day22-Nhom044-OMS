"""Công cụ nhóm cho Day 22 khi mỗi người gán trên CVAT riêng.

Ba lệnh:
  subset  lấy một số ảnh từ một XML CVAT 1.1 (chia prelabel, cắt bản before để so độc lập)
  merge   gộp XML của nhiều người thành một oms.xml (20 ảnh) hoặc pose.xml (8 ảnh), bỏ <meta>
  agree   so bản gán lần đầu với bản gán độc lập lần hai (box theo IoU, pose theo ghế)

Chạy từ gốc repo bằng python của .venv, ví dụ:
  python scripts/team_xml.py merge --kind oms --out exports/before/oms.xml work/inbox/before/*_oms.xml
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, indent, tostring

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8")

import yaml  # noqa: E402
from defusedxml import ElementTree as ET  # noqa: E402

from oms_lab.metrics import score_boxes  # noqa: E402
from oms_lab.normalize import load_manifest_by_name, normalize_xml  # noqa: E402
from oms_lab.pose_score import score_pose  # noqa: E402

MANIFEST = ROOT / "qc" / "pack_manifest.jsonl"


def _read(path: Path):
    raw = path.read_bytes()
    if b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
        raise SystemExit(f"{path}: từ chối XML có DOCTYPE/ENTITY")
    root = ET.fromstring(raw, forbid_dtd=True)
    if root.tag != "annotations":
        raise SystemExit(f"{path}: không phải XML CVAT for images 1.1 (thiếu <annotations>)")
    return root


def _write(images: list[Element], dest: Path) -> None:
    root = Element("annotations")
    SubElement(root, "version").text = "1.1"
    for index, image in enumerate(sorted(images, key=lambda node: node.get("name"))):
        node = copy.deepcopy(image)
        node.set("id", str(index))
        root.append(node)
    indent(root, space="  ")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(tostring(root, encoding="utf-8", xml_declaration=True) + b"\n")


def _names(spec: list[str]) -> set[str]:
    """Nhận 'wa11' hoặc 'd22_wa11.jpg' hoặc 'wa11-wa15'."""
    out = set()
    for item in spec:
        for part in item.split(","):
            part = part.strip()
            if not part:
                continue
            if "-" in part and not part.endswith(".jpg"):
                lo, hi = part.split("-")
                prefix = lo.rstrip("0123456789")
                for number in range(int(lo[len(prefix):]), int(hi[len(prefix):]) + 1):
                    out.add(f"d22_{prefix}{number:02}.jpg")
            else:
                out.add(part if part.endswith(".jpg") else f"d22_{part}.jpg")
    return out


def _annotated(image: Element) -> bool:
    return any(child.tag in {"box", "skeleton", "points", "polygon", "polyline", "tag"} for child in image)


def cmd_subset(args) -> int:
    wanted = _names(args.images)
    root = _read(Path(args.input))
    images = [image for image in root.findall("image") if image.get("name") in wanted]
    missing = wanted - {image.get("name") for image in images}
    if missing:
        raise SystemExit(f"không có trong {args.input}: {sorted(missing)}")
    _write(images, Path(args.out))
    print(f"{len(images)} ảnh -> {args.out}")
    return 0


def cmd_merge(args) -> int:
    manifest = load_manifest_by_name(Path(args.manifest))
    if args.kind == "pose":
        manifest = {name: row for name, row in manifest.items() if row["pose_required"] is True}
    chosen: dict[str, tuple[Element, str]] = {}
    problems = []
    for raw_path in args.inputs:
        path = Path(raw_path)
        for image in _read(path).findall("image"):
            name = image.get("name") or ""
            if name not in manifest:
                problems.append(f"{path.name}: ảnh {name!r} không thuộc phạm vi {args.kind} của gói")
                continue
            row = manifest[name]
            size = (int(image.get("width") or 0), int(image.get("height") or 0))
            if size != (row["width"], row["height"]):
                problems.append(f"{path.name}: {name} kích thước {size}, manifest {row['width']}x{row['height']}")
            tags = {child.tag for child in image}
            if args.kind == "oms" and "skeleton" in tags:
                problems.append(f"{path.name}: {name} có skeleton, phải nằm trong pose.xml")
            if args.kind == "pose" and "box" in tags:
                problems.append(f"{path.name}: {name} có box, phải nằm trong oms.xml")
            if name in chosen:
                previous, source = chosen[name]
                if _annotated(previous) and _annotated(image):
                    problems.append(f"{name}: có nhãn ở cả {source} và {path.name}; chỉ giữ một bản")
                    continue
                if not _annotated(image):
                    continue
            chosen[name] = (image, path.name)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 2
    images = [image for image, _source in chosen.values()]
    for name in sorted(manifest.keys() - chosen.keys()):
        row = manifest[name]
        print(f"CẢNH BÁO: {name} không có trong file nào, thêm ảnh trống", file=sys.stderr)
        images.append(Element("image", name=name, width=str(row["width"]), height=str(row["height"])))
    empty = sorted(image.get("name") for image in images if not _annotated(image))
    _write(images, Path(args.out))
    print(f"{len(images)} ảnh -> {args.out}" + (f"; chưa có nhãn: {', '.join(empty)}" if empty else ""))
    return 0


def _thresholds() -> dict:
    return yaml.safe_load((ROOT / "config" / "thresholds.yaml").read_text(encoding="utf-8"))


def cmd_agree(args) -> int:
    manifest = load_manifest_by_name(Path(args.manifest))
    thresholds = _thresholds()
    report: dict = {}
    by_uid = {row["image_uid"]: name for name, row in manifest.items()}
    if args.oms_first and args.oms_second:
        first = normalize_xml(Path(args.oms_first), manifest)
        second = normalize_xml(Path(args.oms_second), manifest)
        scope = {row["image_uid"] for row in second["images"]}
        gold = [box for box in first["boxes"] if box["image_uid"] in scope]
        score = score_boxes(gold, second["boxes"], thresholds)
        disagreements = []
        for unit in score["units"]:
            if unit["errors"]:
                disagreements.append({
                    "image": by_uid.get(unit["image_uid"], unit["image_uid"]),
                    "kind": unit["kind"],
                    "errors": unit["errors"],
                    "first": unit.get("gold_id"),
                    "second": unit.get("pred_id"),
                })
        report["oms"] = {
            "images": sorted(by_uid[uid] for uid in scope),
            "units": score["n"],
            "disagree_units": score["n_bad"],
            "disagree_rate": score["error_rate"],
            "attr_agreement": score["attr"],
            "iou_pass_rate": score["iou_pass_rate"],
            "disagreements": disagreements,
        }
    if args.pose_first and args.pose_second:
        first = normalize_xml(Path(args.pose_first), manifest)
        second = normalize_xml(Path(args.pose_second), manifest)
        scope = {row["image_uid"] for row in second["images"]}
        a = {(p["image_uid"], p["seat"]): p for p in first["poses"] if p["image_uid"] in scope}
        b = {(p["image_uid"], p["seat"]): p for p in second["poses"]}
        rows = []
        for key in sorted(a.keys() | b.keys()):
            image = by_uid.get(key[0], key[0])
            if key not in a or key not in b:
                rows.append({"image": image, "seat": key[1], "status": "chỉ có ở " + ("lần 1" if key in a else "lần 2")})
                continue
            rows.append({"image": image, "seat": key[1], **score_pose(a[key]["points"], b[key]["points"], thresholds)})
        report["pose"] = rows
    if not report:
        raise SystemExit("cần --oms-first/--oms-second hoặc --pose-first/--pose-second")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    if "oms" in report:
        oms = report["oms"]
        print(f"OMS: {oms['disagree_units']}/{oms['units']} đơn vị bất đồng; thuộc tính {oms['attr_agreement']}")
        for row in oms["disagreements"]:
            print(f"  {row['image']}: {row['kind']} {row['errors']} lần1={row['first']} lần2={row['second']}")
    for row in report.get("pose", []):
        print(f"POSE {row['image']} {row['seat']}: " + (row.get("status") or
              f"state {row['state_accuracy']}, PCK visible {row['visible_pck']} ({row['visible_support']} điểm)"))
    print(f"-> {out}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="team_xml")
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("subset")
    s.add_argument("--input", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--images", nargs="+", required=True, help="vd. wa11-wa15 hoặc wa08 wa13")
    s.set_defaults(func=cmd_subset)
    m = sub.add_parser("merge")
    m.add_argument("--kind", choices=("oms", "pose"), required=True)
    m.add_argument("--out", required=True)
    m.add_argument("--manifest", default=str(MANIFEST))
    m.add_argument("inputs", nargs="+")
    m.set_defaults(func=cmd_merge)
    a = sub.add_parser("agree")
    a.add_argument("--manifest", default=str(MANIFEST))
    a.add_argument("--oms-first")
    a.add_argument("--oms-second")
    a.add_argument("--pose-first")
    a.add_argument("--pose-second")
    a.add_argument("--out", required=True)
    a.set_defaults(func=cmd_agree)
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
