# Quy trình reviewer (Kiên). Chạy từ gốc repo trong PowerShell

```powershell
$P = ".\.venv\Scripts\python.exe"
```

File nhận được bỏ vào `work/inbox/before/`, `work/inbox/independent/`, `work/inbox/after/`. Thư mục `work/` bị gitignore, nên XML gốc còn chứa email CVAT không lên GitHub.

## 1. Gộp bản before (khi đã có 4 file của Anh và Kiên)

```powershell
& $P scripts/team_xml.py merge --kind oms  --out exports/before/oms.xml  work/inbox/before/XuanAnh_oms_before.xml work/inbox/before/QuangHuy_oms_before.xml
& $P scripts/team_xml.py merge --kind pose --out exports/before/pose.xml work/inbox/before/XuanAnh_pose_before.xml work/inbox/before/QuangHuy_pose_before.xml
& $P -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
& $P -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
```

Nếu có dòng "CẢNH BÁO ... thêm ảnh trống" hoặc "chưa có nhãn" ở ảnh lẽ ra phải có người: hỏi lại người gán ảnh đó.

## 2. So với bản độc lập của Khánh

```powershell
& $P scripts/team_xml.py agree --oms-first exports/before/oms.xml --oms-second work/inbox/independent/BaoKhanh_oms_indep.xml --pose-first exports/before/pose.xml --pose-second work/inbox/independent/BaoKhanh_pose_indep.xml --out qc/agreement_before.json
```

- Mỗi dòng bất đồng (`missed`, `extra`, `seat`, `age`, `iou`) hoặc pose có PCK thấp: mở ảnh, quyết định bản nào đúng theo guideline, rồi ghi **một dòng** vào `qc/review_log.csv`.
- Lỗi checker trong `reports/before/issues.csv`: chép `file_name` vào cột `image` và ghi tiếp vào review log.
- `status`: `confirmed` (phải sửa), `ignored` (đúng như ảnh, ví dụ người lớn bế trẻ), `fixed` (sau khi đã sửa), `open` (chưa quyết).
- Gửi danh sách `confirmed` cho người sở hữu ảnh: wa01–05, wa11–15 cho Anh; wa06–10, wa16–20 cho Huy.

## 3. Gộp bản after và kiểm

```powershell
& $P scripts/team_xml.py merge --kind oms  --out exports/after/oms.xml  work/inbox/after/XuanAnh_oms_after.xml work/inbox/after/QuangHuy_oms_after.xml
& $P scripts/team_xml.py merge --kind pose --out exports/after/pose.xml work/inbox/after/XuanAnh_pose_after.xml work/inbox/after/QuangHuy_pose_after.xml
& $P -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
& $P -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
& $P -m oms_lab compare --before reports/before --after reports/after --out reports/compare
& $P scripts/team_xml.py agree --oms-first exports/after/oms.xml --oms-second work/inbox/independent/BaoKhanh_oms_indep.xml --pose-first exports/after/pose.xml --pose-second work/inbox/independent/BaoKhanh_pose_indep.xml --out qc/agreement_after.json
```

- Mục `confirmed` đã sửa thì đổi sang `fixed`. Còn `R_CHILD_REVIEW_FLAG` thì bắt người gán bật `can_review`.
- Bất đồng còn lại sau khi chốt chỉ được là những chỗ đã quyết bản của Khánh sai (ghi rõ trong review log).

## 4. Phiếu QC và quyết định

- Điền `qc/qc_form.csv`: 8 câu yes/no/N/A, bằng chứng gồm tên ảnh và id box (vd. `d22_wa14.jpg b1,b2`), reviewer `Nguyễn Sỹ Kiên`.
- Quyết định Release/Hold/Rework theo RUBRIC.md. Dùng tỷ lệ bất đồng trong `qc/agreement_*.json` và số lỗi before/after làm bằng chứng. Gold của Coach không có trong tay nhóm.

## 5. Bàn giao cho Dũng (trước tối)

1. `& $P -m oms_lab strip-metadata`, sau đó `& $P -m oms_lab verify-submission`. Lần chạy này chỉ còn thiếu báo cáo nhóm của Dũng.
2. Đặt các báo cáo cá nhân nhận được vào `report/team/`.
3. Commit và push: `exports/`, `qc/` (gồm `pack_manifest.jsonl`, hai CSV, `agreement_*.json`), `TEAM.md`, `report/team/*.md`, `scripts/team_xml.py`.
4. Gửi cho Dũng: số liệu của `reports/before`, `reports/after`, `reports/compare` và `qc/agreement_*.json` (thư mục `reports/` bị gitignore), kèm quyết định QC và lý do.
5. Mời Dũng làm collaborator của fork để Dũng push được.
