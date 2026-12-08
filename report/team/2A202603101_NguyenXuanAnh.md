# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Nguyễn Xuân Anh
- **MSSV**: `2A202603101`
- **Nhóm**: `Nhom044` (`K5-L2`, ca sáng `class-a`)

## Phần việc phụ trách

1. **Gán mới OMS (Job 1 — 5 ảnh trống `d22_wa01.jpg`–`d22_wa05.jpg`)**:
   - Vẽ box `person` và `child_seat` theo seat map `zoe_rear_v1` (`S3` trái ảnh, `S4` giữa, `S5` phải ảnh), ôm sát phần nhìn thấy và bật cờ `occluded` khi bị cắt mép khung hoặc che khuất.
   - Gán `age=child` kèm `can_review=true` cho trẻ em tại `d22_wa04.jpg` và `d22_wa05.jpg`.
2. **Sửa prelabel OMS từ `work_noisy.xml` (Job 2 — 5 ảnh `d22_wa11.jpg`–`d22_wa15.jpg`)**:
   - `d22_wa11.jpg`: sửa lỗi `E_SEAT_LAYOUT` (`seat=S1` → `S3`) và vẽ bổ sung `person` tại `S5`.
   - `d22_wa12.jpg`: sửa lỗi `E_SCHEMA` (bổ sung thuộc tính `belt=unknown` cho `person` tại `S3`) và đổi nhãn box tại `S5` từ `person` thành `item` (thùng carton).
   - `d22_wa13.jpg`: giữ `item` (`S5`) và `child_seat` (`S3`), vẽ bổ sung `person` (`age=child`, `can_review=true`) nằm trong ghế trẻ tại `S3`.
   - `d22_wa14.jpg`: xử lý `R_DUP_SEAT` bằng cách xóa 1 box `person` trùng thừa tại `S3`.
   - `d22_wa15.jpg`: sửa nhãn trẻ tại `S5` từ `age=adult` → `age=child`, bật `can_review=true`, và vẽ bổ sung `child_seat` tại `S5`.
3. **Gán Pose 17 điểm (Job 1 — 4 ảnh `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg`)**:
   - Gán ban đầu 5 skeleton (`d22_wa01`: 1, `d22_wa03`: 2, `d22_wa04`: 1, `d22_wa05`: 1), tuân thủ quy ước ID chẵn bên phải ảnh / ID lẻ bên trái ảnh, gắn thuộc tính `seat` khớp với box OMS.
   - Sau bước review `before → after`, thống nhất xóa 2 skeleton `OUT_OF_SCOPE` tại `d22_wa03.jpg` (`S3`) và `d22_wa05.jpg` (`S3`) do không có mốc đầu ID 1–5 và `< 6` điểm `visible` (giữ nguyên box OMS), giữ 3 skeleton hợp lệ ở `d22_wa01.jpg` (`S3`), `d22_wa03.jpg` (`S5`) và `d22_wa04.jpg` (`S3`).

## Đóng góp và kiểm chéo

- **Chuẩn bị và kiểm tra kỹ thuật**: Tạo `.venv`, cài gói ảnh `class-a-student`, chạy `pytest` (`33` test passed), `oms_lab preflight` và chạy checker trên `work_noisy.xml` trước khi gán để nhận diện trước các lỗi schema/layout.
- **Giữ tính độc lập và đối chiếu chéo**: Không xem bản gán lần 2 của Bảo Khánh trên các ảnh giao nhau (`d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`) trước khi export; kết quả đối chiếu độc lập OMS đạt **0 bất đồng** (trong tổng `0/14` bất đồng của 5 ảnh OMS kiểm chéo, `iou_pass_rate = 1.0`, IoU `0.917–0.997`).
- **Các ca đã tự giải quyết và phối hợp sửa sau review**:
  - Xử lý lỗi `E_POSE_GEOM` trên các điểm khớp chân bị cắt ngoài mép khung ở `d22_wa01.jpg` (điểm `16`, `17`) và `d22_wa03.jpg` (điểm `14`, `15` của skeleton `S5`) bằng cách bật cờ `outside` thay vì để tọa độ ngoài khung ở trạng thái `visible`/`occluded`.
  - Bật `can_review=true` để xử lý `R_CHILD_REVIEW_FLAG` cho toàn bộ 4 box trẻ em phụ trách (`d22_wa04.jpg`, `d22_wa05.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`).
  - Phối hợp sửa ca ảnh tối `d22_wa05.jpg` (sau khi tăng sáng gamma `0.35`): mở rộng box `child_seat` `S3` từ `xtl=133.4` ra sát mép trái `x=0.0`, và loại bỏ skeleton `OUT_OF_SCOPE` ở `d22_wa05.jpg` (`S3`) cùng `d22_wa03.jpg` (`S3`).

## Bằng chứng

- **Phạm vi ảnh**: `d22_wa01.jpg`–`d22_wa05.jpg`, `d22_wa11.jpg`–`d22_wa15.jpg` (OMS) và `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg` (Pose).
- **Lỗi prelabel đã sửa từ `reports/noisy/issues.csv`**:
  - `E_SEAT_LAYOUT` (`865da63d190cf090-b1`, `d22_wa11.jpg`)
  - `E_SCHEMA` (`aa8c7f45444d6f79-b2`, `d22_wa12.jpg`)
  - `R_DUP_SEAT` (`16596c5ce08d9d01-b1|16596c5ce08d9d01-b2`, `d22_wa14.jpg`)
- **Kết quả tự kiểm phần cá nhân (`oms_lab normalize` + `oms_lab check --fail-on-confirmed-errors`)**:
  - `n_images = 10`, `n_boxes = 19`, `n_poses = 5` (bản `before`), `n_error = 0`, `n_review = 4` (`R_PENDING` hợp lệ trên 4 box trẻ em đã bật `can_review=true`).
- **Số liệu tổng hợp sau review của nhóm (`reports/compare/compare.json`, `qc/agreement_after.json`, `qc/review_log.csv`)**:
  - Bản `after` toàn nhóm đạt `n_error = 0`, `0/14` bất đồng OMS với bản gán độc lập, đề xuất quyết định QC **`Release`**.
- **Tệp bàn giao**: `oms_xuan_anh.xml`, `pose_xuan_anh.xml` (xuất định dạng `CVAT for images 1.1`, không kèm ảnh).
