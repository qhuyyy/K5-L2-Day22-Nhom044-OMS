# Báo cáo cá nhân Day 22 OMS

**Lê Ngọc Dũng · 2A202603103 · Nhom044 · L2 ca sáng (class-a)**

## Phần việc phụ trách

| Nhóm việc | Phạm vi | Đầu ra chính |
|---|---|---|
| Tổng hợp báo cáo nhóm | Số liệu checker before/after/compare, agreement, phiếu QC và review log do reviewer bàn giao | `report/team/group_report.md` (đủ 4 mục) |
| Kiểm hồ sơ bàn giao | 4 XML trong `exports/`, 2 CSV trong `qc/`, `TEAM.md`, báo cáo cá nhân | Kết quả `strip-metadata` và `verify-submission` |
| Commit, gắn tag và kiểm fork | Fork nhóm `K5-L2-Day22-Nhom044-OMS` | Commit nộp gắn tag `day22-submission` |

## Đóng góp và kiểm chéo

- **Tổng hợp báo cáo nhóm.** Viết 4 mục của `group_report.md` từ số liệu Nguyễn Sỹ Kiên gửi: bảng before/after (0 ERROR ở cả hai bản; 41 box; 9 → 8 skeleton), bảng xử lý 4 skeleton được đối chiếu độc lập, 3 ca pose chưa đủ scope (`wa03` S3, `wa05` S3, `wa09` S5) và căn cứ đề xuất Release.
- **Kiểm chéo hồ sơ QC.** Đối chiếu phiếu QC với `qc/review_log.csv` và `qc/agreement_*.json`:
  - Tổng box khớp: 20 person + 15 `child_seat` + 6 `item` = 41; 22 box `occluded=1` + 19 box `occluded=0` = 41.
  - Review log 22 dòng, không còn dòng `open` hay `confirmed`.
  - Phát hiện phiếu QC mục 5 ghi `belt` "khớp 100% với lượt 2" trong khi `qc/agreement_before.json` và `qc/agreement_after.json` đều ghi `belt: null` (lượt 2 không gán belt). Đã báo reviewer Nguyễn Sỹ Kiên sửa câu bằng chứng thành kiểm bằng mắt; báo cáo nhóm ghi rõ belt không có số đối chiếu.
- **Ca đã giải quyết: căn cứ đề xuất Release.** Số liệu bàn giao dùng tỷ lệ bất đồng với lượt gán độc lập (0/14 trên 5 ảnh) làm ngưỡng ≤ 5% của rubric. Tôi đối chiếu `RUBRIC.md`: ngưỡng Release là tỷ lệ lỗi box so với gold của Coach trên cả 20 ảnh, hai con số này khác nhau. Báo cáo nhóm vì vậy ghi Release là đề xuất của nhóm, dựa trên 0 ERROR, 0/14 bất đồng và bằng chứng QC, đồng thời nêu giới hạn: đối chiếu độc lập chỉ trên 5/20 ảnh OMS và 3/8 ảnh pose, tỷ lệ lỗi chính thức do Coach tính.

## Bằng chứng

- Báo cáo nhóm: `report/team/group_report.md`.
- Kết quả `python -m oms_lab verify-submission`:
  - `strip-metadata` báo 0 tệp cần làm sạch (4 XML reviewer push lên đã sạch metadata).
  - Lần chạy trước khi nhận báo cáo của Nguyễn Xuân Anh và Nguyễn Bảo Khánh dừng ở `report/team: submit exactly one individual report for each MSSV in TEAM.md`.
  - Sau khi đủ 5 báo cáo cá nhân: `Submission format and final annotation schema OK. Pose coverage, QC evidence and reports need review.`
- Tệp tôi đưa lên fork: chỉ `report/team/group_report.md` và `report/team/2A202603103_LeNgocDung.md` (tải lên bằng GitHub web, commit thẳng vào `main`); không đưa JPEG, ZIP, prelabel hay thư mục `work/` lên fork.
- Tag nộp: `day22-submission` gắn tại commit cuối, sau khi đủ 5 báo cáo cá nhân và `verify-submission` đạt. Do không có mặt buổi tối, tôi bàn giao bước gắn tag, kiểm fork ở cửa sổ ẩn danh và nhắc cả nhóm nộp URL cho thành viên giữ fork, kèm đủ lệnh và điều kiện kiểm. SHA xem bằng `git rev-parse day22-submission` hoặc trên trang tag của fork.
- Sử dụng AI: dùng Claude để soạn nháp báo cáo nhóm từ số liệu reviewer bàn giao và kiểm chéo số liệu giữa các tệp QC. Tôi đọc lại, đối chiếu với tệp gốc và chịu trách nhiệm nội dung nộp.
