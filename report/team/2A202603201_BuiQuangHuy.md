# Báo cáo cá nhân Day 22 OMS

**Bùi Quang Huy · 2A202603201 · Nhom044 · L2 ca sáng (class-a)**

## Phần việc phụ trách

| Nhóm việc | Phạm vi ảnh | Loại nhãn |
|---|---|---|
| Gán OMS trên ảnh trống | `d22_wa06`–`d22_wa10` | `person`, `child_seat`, `item` và thuộc tính |
| Sửa prelabel `work_noisy.xml` | `d22_wa16`–`d22_wa20` | như trên |
| Gán pose 17 điểm | `d22_wa08`, `d22_wa09`, `d22_wa20` | skeleton `person` và thuộc tính `seat` |

Ngoài phần gán nhãn, tôi chuẩn bị môi trường cho nhóm:
- cài gói `class-a-student` (tạo `qc/pack_manifest.jsonl`) và chạy checker trên prelabel;
- ghi chú calibration 4 ảnh `d22_c01`–`d22_c04`;
- tách prelabel theo người gán;
- viết `scripts/team_xml.py` để gộp XML của từng máy thành một bản nộp.

Mỗi thành viên gán trên CVAT của máy mình, nên nhóm cần bước gộp này.

## Đóng góp và kiểm chéo

**Gán OMS, 10 ảnh, 22 box sau lần gán đầu.**

| Ảnh | Nhãn |
|---|---|
| wa06, wa07 | Ghế trẻ trống ở S3, gán `child_seat` |
| wa08 | Trẻ trong ghế trẻ S3 (`child`, bật `can_review`), `child_seat` S3, thiếu niên ngồi S5 (`adult`, vì không ở ghế trẻ) |
| wa09 | Ảnh rất tối. Người nằm nghiêng ở S5, ghế sơ sinh trống ở S3 (chỉ thấy khi tăng sáng) |
| wa10 | Hai `item` ở S3 và S5 |

**Lỗi prelabel đã sửa trên wa16–wa20, theo ảnh:**

| Ảnh | Prelabel | Đã sửa thành |
|---|---|---|
| wa16 | `person` S3 adult, `belt=fastened` | `item` S3. Tăng sáng thấy đây là túi xách có quai, không phải người |
| wa17 | Hai `child_seat`, không có người | Thêm trẻ S3 (`child`, `can_review`) |
| wa18 | Hai `child_seat`, không có người | Thêm em bé trong ghế sơ sinh S3 (`child`, `can_review`, `occluded`) |
| wa19 | `person` S3 adult `fastened`; `person` S5 thiếu `belt` | Box S3 là ba lô, đổi thành `item`. Người S5 đặt `not_fastened`: dây chéo không có, quai quần yếm không phải dây an toàn |
| wa20 | Hai `child_seat`, không có người | Thêm trẻ S5 (`child`, `can_review`). Bỏ cờ `occluded` của ghế sơ sinh S3 vì ghế không bị che |

wa17, wa18 và wa20 là ca prelabel bỏ sót trẻ. Checker không báo thiếu người nên phải nhìn ảnh mới thấy. Rubric xếp trẻ bị bỏ sót vào điều kiện Rework, vì vậy đây là phần quan trọng nhất trong phạm vi tôi phụ trách.

**Pose, 4 skeleton.** Tôi gán ID theo phía ảnh: chẵn là bên phải ảnh, lẻ là bên trái ảnh. Điểm ra ngoài khung hoặc không suy được đặt `outside`.

| Ảnh | Người | Ghế | Điểm visible | Ghi chú |
|---|---|---|---|---|
| wa08 | Trẻ | S3 | 13 | |
| wa08 | Thiếu niên | S5 | 14 | Cổ chân 16, 17 ngoài khung |
| wa20 | Trẻ | S5 | 15 | |
| wa09 | Người nằm nghiêng | S5 | 5 | Ca giải quyết, xem bên dưới |

**Ca đã giải quyết: wa09, `UNCERTAIN_SCOPE`.** Người ở S5 nằm nghiêng, quay lưng trong ảnh rất tối. Thấy được tai trái ảnh (ID 5), vai 7, khuỷu 9, hông 12 và 13, tổng cộng 5 điểm visible, dưới ngưỡng 6 nhưng có mốc đầu. Theo guideline, người phụ trách quyết. Tôi giữ skeleton vì các điểm thân đều nằm trên phần áo được chiếu sáng và kiểm được. 12 điểm còn lại để `outside`, box OMS giữ nguyên. Quyết định này đã ghi vào `qc/review_log.csv`.

**Tự kiểm trước khi bàn giao.** Tôi chạy `normalize` và `check` trên chính export của mình, rồi vẽ box và skeleton lên ảnh đã tăng sáng để đối chiếu. Lần kiểm này bắt được và tôi đã sửa trước khi gửi reviewer:
- 4 box trẻ chưa bật `can_review` (`R_CHILD_REVIEW_FLAG` ở wa08, wa17, wa18, wa20);
- thiếu `child_seat` S3 ở wa09 và `item` S3 ở wa16, hai chỗ trong vùng tối;
- 3 skeleton còn để `seat` mặc định S3 (wa08 thiếu niên, wa09, wa20) thay vì S5. Lỗi này làm skeleton không nối được với box person cùng ghế.

**Kiểm chéo cho thành viên khác.** Tôi tách prelabel thành `prelabel_XuanAnh_wa11-wa15.xml` và `prelabel_QuangHuy_wa16-wa20.xml`. Tôi viết `scripts/team_xml.py`, cho reviewer dùng các lệnh sau:
- `merge` gộp XML: kiểm tên và kích thước ảnh theo manifest, bỏ `<meta>` chứa email CVAT, báo khi hai người cùng gán một ảnh;
- `agree` so bản gán đầu với bản độc lập: box theo IoU và thuộc tính, pose theo ghế.

Tôi đã chạy thử các lệnh trên prelabel và trên export thật của mình.

## Bằng chứng

- Export của tôi: `QuangHuy_oms_before.xml` (10 ảnh, 22 box) và `QuangHuy_pose_before.xml` (4 skeleton), đã gửi reviewer để gộp vào `exports/before/`.
- Kết quả checker trên phần của tôi: `{"n_images": 10, "n_boxes": 22, "n_poses": 4, "n_error": 0, "n_review": 5}`. Có 4 `R_PENDING`, nghĩa là box trẻ đã bật `can_review` để chờ review, và 1 `R_SCOPE` ở wa09.
- Skeleton wa09: `bfbfd55b1e3ce714-p1`, dòng `d22_wa09.jpg` trong `qc/review_log.csv`, trạng thái `ignored` kèm lý do.
- Prelabel ban đầu: checker báo `E_SEAT_LAYOUT` wa11, `E_SCHEMA` wa12 và wa19, `R_DUP_SEAT` wa14 (4 dòng đầu của `qc/review_log.csv`). Trong phần của tôi, wa19 thiếu `belt` đã được sửa.
- Lệnh chạy lại phần tự kiểm:

  ```text
  python -m oms_lab normalize --input <thư mục chứa QuangHuy_oms_before.xml và QuangHuy_pose_before.xml> --manifest work/images.jsonl --out work/mine
  python -m oms_lab check --input work/mine --out reports/mine --config config/lab.yaml
  python scripts/team_xml.py merge --kind oms --out exports/before/oms.xml <XML OMS của từng người>
  ```

- Sử dụng AI: tôi dùng Claude Code để chạy checker, vẽ box và skeleton lên ảnh tăng sáng để tự kiểm, và viết `scripts/team_xml.py`. Mọi nhãn do tôi gán trên CVAT. Các điểm AI nêu ra tôi đều mở ảnh kiểm lại trước khi sửa.
