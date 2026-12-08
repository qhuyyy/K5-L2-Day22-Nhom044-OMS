# Báo cáo cá nhân Day 22 OMS

Nguyễn Bảo Khánh · 2A202603191 · Vai trò D: gán độc lập lần hai

## Phần việc phụ trách

- **Gán độc lập lần hai OMS** trên 5 ảnh `d22_wa08`, `d22_wa11`, `d22_wa13`, `d22_wa15`, `d22_wa17`. Làm trong task CVAT riêng `class-a-Nhom044-OMS-R2`. Gán từ ảnh trống, không nạp `work_noisy.xml`.
- **Gán độc lập lần hai pose 17 điểm** trên 3 ảnh `d22_wa08`, `d22_wa13`, `d22_wa20`. Làm trong task CVAT riêng `class-a-Nhom044-Pose-R2`.
- Không mở XML của lượt gán thứ nhất cho đến khi đã export xong hai task.
- Export theo định dạng CVAT for images 1.1, bỏ khối `<meta>`, rồi bàn giao cho reviewer.
- Viết bằng chứng cho 8 câu của phiếu QC trên phạm vi ảnh mình gán.

## Đóng góp và kiểm chéo

**Kết quả bàn giao**

| Tệp | Nội dung |
|---|---|
| `exports/r2/oms_r2.xml` | 5 ảnh, 14 box: 9 `person`, 5 `child_seat`, 1 `item` |
| `exports/r2/pose_r2.xml` | 3 ảnh, 4 skeleton, mỗi skeleton đủ 17 ID |

**Kết quả reviewer đối chiếu với lượt gán thứ nhất**

- **OMS: 0/14 box bất đồng.** Lớp, ghế, `age`, `belt` và `can_review` của cả 14 box khớp với lượt gán thứ nhất.
- **Pose:** reviewer chốt theo bản của mình cho 3 skeleton là wa08 S3, wa08 S5 và wa13 S3.

**Các quyết định gán đã áp dụng**

- *Ghế và tuổi.* Ghế xác định theo vị trí hông, nên chỉ dùng S3 và S5. S4 trống ở cả 5 ảnh. Bốn trẻ ngồi trong ghế trẻ em cùng ghế (wa08 S3, wa13 S3, wa15 S5, wa17 S3) được gán `age=child` và `can_review=true`. Ghế trẻ trống ở wa17 S5 vẫn gán `child_seat`.
- *Belt.* Tám người gán `not_fastened` vì dây đỏ treo trên cột xe, không chéo qua vai–hông. Một người gán `unknown`.
- *Item.* wa13 S5 là túi xách, cạnh ngắn 185 px.
- *Pose.* Cả 4 skeleton đều đủ scope: có 10–15 điểm visible và có mốc đầu. Không có ca `UNCERTAIN_SCOPE`.

**Một ca đã giải quyết: quy ước `occluded` khi box bị cắt khung**

Ban đầu mình chỉ bật `occluded` cho `child_seat` bị trẻ che, theo cách hiểu "occluded là bị vật khác che". Guideline không nói rõ trường hợp box bị mép ảnh cắt.

Mình đối chiếu `demo/checkpoints/D1_annotated.xml` và `D3_corrected.xml`. Cả 10 box chạm mép ảnh ở đó đều có `occluded=1`, kể cả ghế trẻ trống ở d03. Mình làm theo file mẫu này: bật thêm cờ cho 4 `person` bị mép ảnh cắt (wa08 S5, wa11 S3, wa11 S5, wa15 S3), lưu, rồi export lại.

Có hai box chỉ chạm nhẹ mép dưới và vẫn nhìn rõ gần trọn, nên mình giữ `occluded=0` và ghi lý do vào câu 7 của phiếu QC:
- wa13 person S3, trẻ sơ sinh;
- wa17 child_seat S5, ghế trống.

**Ca để reviewer chú ý**

- *wa08 S5.* Người này trông nhỏ nhưng ngồi thẳng trên băng ghế, không có ghế trẻ. Mình gán `adult` vì guideline chỉ cho gán `child` khi có căn cứ và không cho đoán tuổi theo kích thước.
- *wa11 S5, belt `unknown`.* Người này cúi về trước, vùng vai–ngực bị tay và mép phải ảnh che, nên không đủ căn cứ cho `fastened` hay `not_fastened`.

## Bằng chứng

- Task CVAT: #81 `class-a-Nhom044-OMS-R2`, #82 `class-a-Nhom044-Pose-R2`.
- Tệp export: [exports/r2/oms_r2.xml](../../exports/r2/oms_r2.xml) và [exports/r2/pose_r2.xml](../../exports/r2/pose_r2.xml). Kích thước 960×640 khớp `work/images.jsonl`.
- Phiếu QC: [qc/qc_form.csv](../../qc/qc_form.csv), câu 1–8. Câu 5 ghi bằng chứng belt, câu 7 ghi quy ước `occluded`.
- Mẫu đối chiếu `occluded`: `demo/checkpoints/D1_annotated.xml`.
- Kết quả đối chiếu hai lượt: [qc/review_log.csv](../../qc/review_log.csv) và mục "Before/after và ca khó" trong [báo cáo nhóm](group_report.md).
