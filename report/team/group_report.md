# Báo cáo nhóm Day 22 OMS

**Nhom044 · L2 ca sáng (`class-a`) · gói `class-a-student` (`d22_wa01.jpg`–`d22_wa20.jpg`)**
Fork: https://github.com/qhuyyy/K5-L2-Day22-Nhom044-OMS · Phân công: [TEAM.md](../../TEAM.md)

## Seat map và bộ dữ liệu

- **Ca và gói:** ca sáng, gói `class-a-student`, 20 ảnh bài làm 960×640. Gói được cài bằng `install-pack`, SHA-256 khớp, giữ nguyên `qc/pack_manifest.jsonl`.
- **Seat map:** `config/seat_maps/zoe_rear.json` (`zoe_rear_v1`), camera nhìn băng ghế sau 3 chỗ: trái ảnh là **S3**, giữa là **S4**, phải ảnh là **S5**; cả ba ghế đều quan sát được, camera không nhìn S1/S2. Ảnh của gói không có người ngồi ghế giữa nên S4 để trống. Nhóm không suy ghế từ vị trí x khi seat map không cho phép. Bản cuối có 41 box: 25 box S3, 16 box S5, không có box S1/S2.
- **Phạm vi nhãn:** `oms.xml` gồm 20 ảnh. `pose.xml` gồm 8 ảnh có `pose_required=true`: `wa01, wa03, wa04, wa05, wa08, wa09, wa13, wa20`. Các ảnh `wa11`–`wa20` sửa từ nhãn khởi tạo `work_noisy.xml`, không nộp lại nguyên file đó.
- **Dữ liệu và giấy phép:** ảnh SVIRO, giấy phép CC BY-NC-SA 4.0 (`data/licenses/SVIRO.md`, `docs/DATA_USAGE.md`). Chỉ dùng cho học tập phi thương mại. Không đưa JPEG của gói lớp, file ZIP hay prelabel lên fork.

## Before/after và ca khó

**Số liệu checker** (`reports/compare/compare.json`):

| Bản | Ảnh | Box | Skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|
| before | 20 | 41 | 9 | 0 | 9 |
| after | 20 | 41 | 8 | 0 | 9 |

9 REVIEW còn lại gồm 8 `R_PENDING` (8 box trẻ đã bật `can_review=true`, đều đã mở ảnh xác nhận) và 1 `R_SCOPE` ở `d22_wa09.jpg` S5 (đã giải trình bên dưới).

**Lỗi của nhãn khởi tạo đã sửa trong lượt 1:** `wa11` gán ghế S1 không tồn tại trên camera (`E_SEAT_LAYOUT`, đã sửa thành S5); `wa12`, `wa19` thiếu `belt` (`E_SCHEMA`); `wa14` có hai person cùng ghế S3 (`R_DUP_SEAT`, đã xóa box thừa); `wa16`, `wa19` gán nhầm đồ vật thành person (đã đổi thành `item`); `wa17`, `wa18`, `wa20` bỏ sót trẻ (đã bổ sung).

**Đối chiếu hai lượt gán độc lập** (`qc/agreement_before.json`, `qc/agreement_after.json`), lượt 2 do Nguyễn Bảo Khánh gán:
- **OMS** trên `wa08, wa11, wa13, wa15, wa17`: 0/14 đơn vị bất đồng; `label`, `seat`, `age` khớp 1.0; IoU 0.917–0.997. Lượt 2 không có nhãn `belt` để so (`belt: null`), nên `belt` được kiểm bằng mắt trong phiếu QC.
- **Pose** trên `wa08, wa13, wa20`:

| Ảnh · ghế | Before | Xử lý của reviewer | After |
|---|---|---|---|
| `wa08` S3 | state 0.765, visible_pck 0.308 | Trẻ cúi đầu, tóc che mũi/mắt; chốt theo bản Khánh | 1.0 / 1.0 |
| `wa08` S5 | state 0.882, visible_pck 0.357 | Vai 6 lệch 37 px, gối 14 lệch 60 px; chốt theo bản Khánh | 1.0 / 1.0 |
| `wa13` S3 | thiếu skeleton ở lượt 1 | Trẻ thấy rõ đầu, 13 điểm visible (IN_SCOPE); bổ sung | 1.0 / 1.0 |
| `wa20` S5 | state 1.0, visible_pck 0.80 | 3 điểm lệch nhỏ vẫn trên vùng khớp; giữ bản lượt 1 | 1.0 / 0.80 |

**Pose chưa đủ scope (có bằng chứng):**
- `d22_wa03.jpg` S3: chỉ 4 điểm visible, cả 5 mốc đầu (ID 1–5) đều outside, người cúi gập quay mặt khuất. Xếp OUT_OF_SCOPE, đã xóa skeleton, giữ box OMS.
- `d22_wa05.jpg` S3: trẻ nằm trong vùng tối, 0 điểm visible, đầu khuất hoàn toàn. Xếp OUT_OF_SCOPE, đã xóa skeleton, giữ box OMS `can_review=true`.
- `d22_wa09.jpg` S5: 5 điểm visible, dưới ngưỡng 6 nhưng có mốc đầu (tai 5). Xếp UNCERTAIN_SCOPE, nhóm quyết giữ skeleton vì vai, khuỷu, hông thấy rõ trên phần thân được chiếu sáng; các điểm còn lại để outside.

**Sửa OMS ở bản after:** mở rộng box `child_seat` S3 của `wa05` sát mép trái (`xtl` 133.4 → 0.0) sau khi tăng sáng ảnh; bật `occluded=1` cho person S5 bị cắt khung ở `wa09` và `wa19`.

## QC và quyết định bàn giao

- Phiếu QC 4: [qc/qc_form.csv](../../qc/qc_form.csv). Cả 8 mục trả lời `yes`, mỗi mục ghi tên ảnh và mã box làm bằng chứng. Người kiểm: Nguyễn Sỹ Kiên.
- Review log: [qc/review_log.csv](../../qc/review_log.csv). 22 dòng, 12 `fixed`, 10 `ignored`, không còn dòng `open` hay `confirmed`.
- **Đề xuất: Release.** Căn cứ:
  1. Bản after đạt 0 ERROR; 9 REVIEW đều đã mở ảnh đối chiếu và ghi lý do.
  2. OMS khớp 100% với bản gán độc lập trên 5 ảnh (0/14 bất đồng), không có cặp nào dưới ngưỡng IoU.
  3. Đủ 20 person (12 adult, 8 child) và 15 `child_seat` (7 ghế trống vẫn có box); 8/8 trẻ ngồi trong ghế trẻ cùng ghế và đã bật `can_review`.
  4. Pose: 8 skeleton đủ 17 ID, mỗi skeleton có box person cùng ảnh, cùng ghế; các ca chưa đủ scope đã ghi bằng chứng.
- **Giới hạn:** tỷ lệ lỗi box cuối cùng do Coach tính theo gold của ca. Nhóm chỉ đối chiếu độc lập trên 5/20 ảnh OMS và 3/8 ảnh pose. `belt` không có lượt 2 để so, chỉ dựa trên kiểm tra bằng mắt.

## Phân công và lệnh chạy lại

Phân công chi tiết trong [TEAM.md](../../TEAM.md): Xuân Anh và Quang Huy gán lượt 1; Bảo Khánh gán độc lập lượt 2; Sỹ Kiên review, chốt bản after và QC; Ngọc Dũng tổng hợp báo cáo và bàn giao.

Chạy từ gốc fork, trong terminal đã kích hoạt `.venv` (PowerShell có thể dùng `& .\.venv\Scripts\python.exe` thay cho `python`):

```text
python -m pip install -r requirements.txt
python -m oms_lab install-pack --pack "../class-a-student"
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python scripts/team_xml.py agree --oms-first exports/after/oms.xml --oms-second work/inbox/independent/BaoKhanh_oms_indep.xml --pose-first exports/after/pose.xml --pose-second work/inbox/independent/BaoKhanh_pose_indep.xml --out qc/agreement_after.json
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```

Bản gán độc lập của Khánh nằm trong `work/inbox/independent/` trên máy reviewer (thư mục `work/` không lên git), nên lệnh `agree` chỉ chạy lại được trên máy có thư mục đó.
