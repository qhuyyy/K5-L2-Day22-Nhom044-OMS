# Báo cáo cá nhân Day 22 OMS

**Nguyễn Sỹ Kiên · 2A202603245 · Nhom044 · L2 ca sáng (class-a)**

## Phần việc phụ trách

| Nhóm việc | Phạm vi | Đầu ra chính |
|---|---|---|
| Gộp bản `before` và chạy checker | 20 ảnh OMS (`d22_wa01`–`d22_wa20`), 8 ảnh Pose (`wa01, wa03, wa04, wa05, wa08, wa09, wa13, wa20`) | `exports/before/oms.xml`, `exports/before/pose.xml`, `reports/before/` |
| Đối chiếu độc lập lần 2 (agreement) | 5 ảnh OMS (`wa08, wa11, wa13, wa15, wa17`), 3 ảnh Pose (`wa08, wa13, wa20`) so với Nguyễn Bảo Khánh | `qc/agreement_before.json`, `qc/agreement_after.json` |
| Review trực quan toàn bộ tập ảnh & chỉnh sửa chốt bản `after` trên CVAT | 20 ảnh OMS (kể cả tăng sáng gamma 0.35 cho 4 ảnh tối `wa05, wa09, wa12, wa16`) và 8 ảnh Pose | `exports/after/oms.xml`, `exports/after/pose.xml` |
| Ghi review log, điền phiếu QC 4, chạy checker `after`/`compare` và chốt quyết định QC | Toàn bộ lỗi prelabel, cảnh báo `REVIEW`, bất đồng độc lập và 8 câu QC 4 | `qc/review_log.csv`, `qc/qc_form.csv`, `reports/after/`, `reports/compare/`, đề xuất **Release** |

## Đóng góp và kiểm chéo

**1. Gộp bản `before` và kiểm tra tự động.**
- Nhận 4 file XML lượt 1 từ Nguyễn Xuân Anh (`wa01–05`, `wa11–15`) và Bùi Quang Huy (`wa06–10`, `wa16–20`), 2 file XML gán độc lập lượt 2 cùng bản nháp QC lượt 2 từ Nguyễn Bảo Khánh.
- Gộp bằng `scripts/team_xml.py merge` ra `exports/before/oms.xml` (20 ảnh, 41 box) và `exports/before/pose.xml` (8 ảnh, 9 skeleton). Checker `reports/before` cho kết quả `0 ERROR`, `9 REVIEW` (8 `R_PENDING` cho 8 box trẻ đã bật `can_review=true` và 1 `R_SCOPE` tại `d22_wa09.jpg` S5).
- Xác nhận 4 lỗi khởi tạo trong `work_noisy.xml` (`E_SEAT_LAYOUT` `wa11`, `E_SCHEMA` `wa12` & `wa19`, `R_DUP_SEAT` `wa14`) đều đã được Anh và Huy sửa đúng trong bản `before` → cập nhật trạng thái `fixed` trong `qc/review_log.csv`.

**2. Đối chiếu độc lập (`agree`) và soi trực quan từng ảnh.**
- **OMS (5 ảnh đối chiếu, 14 box):** Bản `before` khớp **100%** với bản độc lập của Khánh (`0/14` đơn vị bất đồng; `label=1.0`, `seat=1.0`, `age=1.0`, `belt: null` do không có số đối chiếu tự động trong `agreement_*.json` nên kiểm bằng mắt trên 20 person, `IoU` từ `0.917` đến `0.997`).
- **Soi tăng sáng 4 ảnh tối (`wa05, wa09, wa12, wa16`):** Phát hiện box `child_seat` S3 trên `d22_wa05.jpg` của lượt 1 bị hụt ~1/3 phần bên trái (`xtl=133.4` trong khi thân ghế sơ sinh xoay ngược kéo tới sát mép trái `x=0`). Đồng thời phát hiện `person` S5 trên `d22_wa09.jpg` và `d22_wa19.jpg` bị cắt khung ở mép ảnh nhưng chưa bật `occluded=1`.
- **Pose (8 ảnh, đối chiếu 3 ảnh `wa08, wa13, wa20`):** Phát hiện 5 vấn đề lớn mà checker tự động không báo `ERROR`:
  1. `d22_wa13.jpg` S3 bị thiếu hoàn toàn trong `XuanAnh_pose_before.xml` (trong khi trẻ sơ sinh nhìn rõ đầu và 13 điểm visible, `IN_SCOPE`).
  2. `d22_wa03.jpg` S3 thuộc `OUT_OF_SCOPE` (chỉ 4 điểm visible, cả 5 mốc đầu 1–5 đều `outside`, lại bị ngược trái/phải khuỷu 8/9 và cổ tay 10/11).
  3. `d22_wa05.jpg` S3 thuộc `OUT_OF_SCOPE` (0 điểm visible, cả 5 mốc đầu `outside`, ngược trái/phải cả 6 cặp khớp thân 6–17).
  4. `d22_wa08.jpg` S3 có `state_accuracy=0.765`, `visible_pck=0.308` giữa bản Huy và Khánh (mở ảnh phóng to: trẻ cúi đầu bị tóc che mũi/mắt 1, 2 phải là `occluded`, mắt trái 3 là `outside`; gối 14, 15 và cổ chân 16 bản Khánh bám sát khớp hơn).
  5. `d22_wa08.jpg` S5 có `state_accuracy=0.882`, `visible_pck=0.357` (vai phải 6 bản trước cao sát cằm lệch 37 px, hông 12/13 quá sát, gối phải 14 lệch 60 px khỏi trục đùi; bản Khánh đúng khớp hơn).
  - Riêng `d22_wa20.jpg` S5 đạt `state_accuracy=1.0`, `visible_pck=0.80` (12/15 điểm trong ±5 px, 3 điểm lệch nhỏ ở vùng khớp vai/gối) → chốt `ignored`, giữ bản Huy. `d22_wa09.jpg` S5 (`UNCERTAIN_SCOPE`, 5 visible + tai 5) giữ nguyên quyết định giữ skeleton của Huy.

**3. Ca khó đã giải quyết: chốt `d22_wa05.jpg` (OMS + Pose) và `d22_wa08.jpg` (Pose).**
- Trên `d22_wa05.jpg`, ảnh gốc rất tối nên mắt thường khó thấy cạnh trái ghế trẻ sơ sinh và vị trí đầu bé. Tôi tăng sáng gamma 0.35 để kiểm tra: xác nhận ghế sơ sinh xoay ngược kéo ra sát `x=0` (giống cấu trúc `d22_wa18.jpg`), còn đầu bé khuất sâu trong vùng tối không có mốc đầu (ID 1–5 đều `outside`). Từ đó tôi kéo lại box `child_seat` S3 (`ccd364e53932983f-b1`) thành `[0.0, 371.7, 390.0, 640.0]` trên CVAT để không mất điểm IoU ở C2, đồng thời xóa skeleton `OUT_OF_SCOPE` và giữ nguyên box OMS trẻ (`ccd364e53932983f-b2`, `can_review=true`).
- Trên `d22_wa08.jpg`, tôi phóng to đối chiếu song song hai bản pose của Huy và Khánh trên cùng ảnh gốc, xác định bản Khánh bám đúng vị trí khớp vai/hông/gối và trạng thái che khuất mặt trẻ, sau đó chốt và export bản cuối vào `exports/after/pose.xml` khiến `agreement_after.json` tăng lên `state=1.0`, `visible_pck=1.0` ở cả `wa08` S3, `wa08` S5 và `wa13` S3.

**4. Hoàn tất QC 4 và bàn giao.**
- Chạy `strip-metadata`, `normalize`, `check --fail-on-confirmed-errors`, `compare` và `agree` trên bản `after`: `exports/after/` đạt **20 ảnh / 41 box / 8 skeleton**, **`0 ERROR`**, **`9 REVIEW`** (8 `R_PENDING` hợp lệ + 1 `R_SCOPE` `wa09` đã giải trình), 8/8 skeleton nối khớp `seat` với box `person` trong OMS.
- Điền đủ 8/8 câu `qc/qc_form.csv` kèm tên ảnh và mã box cụ thể (tham chiếu thêm bản nháp lượt 2 của Bảo Khánh), cập nhật toàn bộ 22 dòng trong `qc/review_log.csv`, đề xuất quyết định **Release** và bàn giao số liệu `reports/before/`, `reports/after/`, `reports/compare/` cho Lê Ngọc Dũng tổng hợp `group_report.md`.

## Bằng chứng

- Bản trước/sau đã làm sạch metadata: `exports/before/{oms,pose}.xml` và `exports/after/{oms,pose}.xml`.
- Số liệu `reports/compare/compare.json`:
  - `before`: `{"n_images": 20, "n_boxes": 41, "n_poses": 9, "n_error": 0, "n_review": 9}`
  - `after`: `{"n_images": 20, "n_boxes": 41, "n_poses": 8, "n_error": 0, "n_review": 9}` (đã bỏ 2 skeleton `OUT_OF_SCOPE` ở `wa03` S3, `wa05` S3 và bổ sung 1 skeleton `IN_SCOPE` ở `wa13` S3).
- Tệp đối chiếu độc lập: `qc/agreement_before.json` và `qc/agreement_after.json` (OMS `0/14` bất đồng; Pose `wa08` S3/S5 và `wa13` S3 đều tăng lên `state=1.0, visible_pck=1.0`; `wa20` S5 `state=1.0, visible_pck=0.80`).
- Hồ sơ QC: `qc/review_log.csv` (22 dòng, 12 `fixed`, 10 `ignored`, 0 `open`/`confirmed` tồn đọng) và `qc/qc_form.csv` (8/8 câu `yes` kèm mã box).
- Các lệnh chạy lại đã kiểm chứng:

  ```powershell
  $P = ".\.venv\Scripts\python.exe"
  & $P -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
  & $P -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
  & $P -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
  & $P -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
  & $P -m oms_lab compare --before reports/before --after reports/after --out reports/compare
  & $P scripts/team_xml.py agree --oms-first exports/after/oms.xml --oms-second work/inbox/independent/BaoKhanh_oms_indep.xml --pose-first exports/after/pose.xml --pose-second work/inbox/independent/BaoKhanh_pose_indep.xml --out qc/agreement_after.json
  & $P -m oms_lab strip-metadata
  & $P -m oms_lab verify-submission
  ```

- Sử dụng AI: tôi dùng trợ lý AI để hỗ trợ chạy lệnh kiểm tự động, xuất ảnh tăng sáng/overlay đối chiếu hai bản gán độc lập và rà soát định dạng CSV/XML. Toàn bộ việc chỉnh sửa box/pose trên CVAT, xác minh trên ảnh gốc và quyết định QC đều do tôi trực tiếp kiểm tra và chịu trách nhiệm.

