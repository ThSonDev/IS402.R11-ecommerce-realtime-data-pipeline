# Nội dung slide bản 2 (24/11/2026)

Sinh tự động từ `slides/tools/build.py`: 33 slide, ước tính 16:45 nói kể cả video demo 3:01 (xem `SCRIPT.md`). Cách trình bày ở `DESIGN.md`.

Quy tắc: trên slide không có đường dẫn file hay tên nội bộ; đường dẫn nguồn nằm ở cột cuối bảng này và trong Speaker Notes.


## Phần 1 · Mở đầu · Sơn

| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |
|---|---|---|---|
| 1 | (bìa) | 18 |  |
| 2 | Lúc 18:10 UTC ngày 14/11/2019, đơn mua về 0 dù khách vẫn xem hàng | 28 | Dữ liệu thật REES46, tháng 11/2019 · đếm theo phút, giờ UTC |
| 3 | Mega Sale gấp nhiều lần ngày thường: sai một phút là mất tiền | 31 |  |
| 4 | Làm đúng 4 luật, đo bằng precision, recall, độ trễ và chi phí | 26 |  |
| 5 | Một hệ thống, ba luồng dữ liệu và một lớp điều khiển | 43 | Nguồn: docs/architecture.drawio.svg (số ①–⑬ là luồng dữ liệu, chữ A–E là điều khiển), docs/architecture.md. |
| 6 | Event đến Stream Analytics trong dưới nửa giây; KPI hiện sau 1–3 phút vì cố ý chờ event trễ | 22 |  |
| 7 | Mỗi chặng một công nghệ, mỗi dịch vụ một nhóm IaaS/PaaS/FaaS/SaaS, và mỗi lựa chọn đều có lý do | 41 | Không có IaaS (không máy ảo). Azure SQL PaaS, Entra ID SaaS; Grafana chạy máy cá nhân, ngoài cloud. Nguồn: docs/son-report.md mục 1. |

## Phần 2 · Dữ liệu và Kafka · Minh

| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |
|---|---|---|---|
| 8 | REES46 tháng 11/2019: một đợt sale thật và hai sự cố thật | 37 | REES46, Kaggle mkechinov/ecommerce-behavior-data-from-multi-category-store. Dung lượng: docs/minh-report.md mục 1 (JSON ~637 byte/event, phát lại cả tháng). |
| 9 | Event Hubs: 4 partition, key theo user, mỗi bên chỉ có đúng quyền cần | 21 |  |
| 10 | Ghi vào Event Hubs 1 đơn vị nhận kịp 1,000 event/giây; đọc từ Kafka local ~700,000, đọc Event Hubs chưa đo | 23 |  |
| 11 | Ba region chênh nhau vài chục mili giây; koreacentral thấp nhất cả hai lần, nhưng hai lần đo chưa đủ kết luận chắc | 22 |  |

## Phần 3 · Xử lý luồng và lưu trữ · Thắng

| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |
|---|---|---|---|
| 12 | Một query đọc Event Hubs một lần rồi chia ra 7 đầu ra | 23 | Trích và rút gọn từ stream/query.asaql. Mỗi FROM [events] là một receiver, tối đa 5 mỗi partition và consumer group, nên chỉ đọc một lần. |
| 13 | Bốn luật dùng bốn kỹ thuật của Stream Analytics | 34 | Mẫu nhỏ, đo trên kịch bản chèn có nhãn, buổi chạy 22/11. Bot: cửa sổ tumbling có thể chia đơn qua ranh giới phút. Nguồn: stream/query.asaql, docs/e2e-run.md, docs/thang-report.md. |
| 14 | Tính theo giờ xảy ra, không theo giờ đến: nếu không, số sai mà không có lỗi nào báo | 25 | Nguồn: docs/event-time-policy.md; e2e 17/11 (76,790 event, 3,803 trễ, late-delay 50 s). |
| 15 | Kiến trúc bronze, silver, gold: file thô, view sạch, star schema cho báo cáo | 29 |  |
| 16 | Gold là star schema: một bảng sự kiện ở giữa, năm bảng chiều xung quanh | 25 | Nguồn: warehouse/README.md, docs/architecture.md (Star schema), CLAUDE.md (giá Synapse serverless 6 USD/TB quét). |
| 17 | Parquet nhanh hơn vì lưu theo cột: chỉ đọc 330 MB trên file 1.19 GB, nhanh hơn CSV.gz khoảng 5 lần | 28 |  |
| 18 | Ở 1.2 GB laptop nhanh hơn Synapse serverless; cloud thắng ở chỗ khác | 22 | Nguồn: docs/minh-report.md mục 1.3 (median 3 lần, DuckDB; Laptop 1 Ryzen 9, Synapse japaneast). |

## Phần 4 · Vận hành: Grafana và Telegram · Sơn

| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |
|---|---|---|---|
| 19 | Hai dashboard cho hai nhóm người: Grafana cho vận hành, Power BI cho kinh doanh | 24 | Cả hai đều theo phút vì Stream Analytics gom cửa sổ 1 phút; Grafana làm mới trang mỗi 5 giây. Nguồn: dashboards/grafana/README.md, METRICS.md. |
| 20 | Grafana war room: một màn hình cho người trực sale | 25 | Ảnh cắt từ video quay 24/11/2026 (1500×654): sẽ thay bằng ảnh chụp lại nếu có. Nguồn: dashboards/grafana/README.md. |
| 21 | Telegram nhận một tin gộp nhiều cảnh báo, có tên luật, đối tượng và ngưỡng | 24 | Ảnh cắt từ video quay 24/11/2026. Nguồn: functions/README.md, docs/architecture.md mục Luồng cảnh báo. |

## Phần 5 · Power BI · Tuấn

| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |
|---|---|---|---|
| 22 | Dashboard real-time: KPI lên Power BI mỗi phút, không cần bấm làm mới | 23 | Ảnh chụp 23/11/2026. Nguồn: dashboards/powerbi/METRICS.md mục 4. |
| 23 | Báo cáo lịch sử 4 trang, mỗi trang trả lời một nhóm câu hỏi | 35 | Ảnh chụp 23/11/2026 (Tuấn). Đọc từ Synapse (mô hình sao) và bảng cảnh báo Azure SQL. Nguồn: dashboards/powerbi/METRICS.md mục 3. |
| 24 | Một báo cáo, 6 vai trò: mỗi người chỉ thấy phần của mình | 25 | Thử bằng tài khoản thật: Thắng thuộc vai trò Shopee, Minh vai trò Tiki. Nguồn: docs/tuan-report.md. |
| 25 | Báo cáo có bố cục riêng cho điện thoại: đã thử trên máy thật, có nút chuyển trang | 15 |  |

## Phần 6 · Hạ tầng, chi phí và kết · Sơn

| # | Tiêu đề trên slide | Giây | Nguồn tra cứu trong repo |
|---|---|---|---|
| 26 | Hạ tầng là code, triển khai bằng OIDC: không có secret trong CI | 27 | Nguồn: docs/architecture.md mục IaC và CI/CD, .github/workflows/, CLAUDE.md mục Azure. |
| 27 | Cả đồ án tốn 2.14 USD trên budget 30 USD, theo số liệu từ Azure portal | 22 | Cost Management ~00:40 ngày 24/11/2026; chưa gồm buổi quay demo (số trễ 8–24 giờ). Ảnh gốc: docs/images/. Số liệu: docs/son-report.md mục 2. |
| 28 | Bảy giới hạn quyết định cách nhóm vận hành: mỗi giới hạn có một cách giải | 24 |  |
| 29 | Bảo mật theo quyền tối thiểu: không mật khẩu SQL, mỗi bên một quyền, secret không nằm trong Git | 25 | Trung thực về giới hạn: Event Hubs dùng SAS tách hai policy, Stream Analytics → Storage dùng account key (docs/architecture.md, mục D). Nguồn: docs/son-report.md mục 4. |
| 30 | Demo: sự cố thật và 3 kịch bản gian lận đều được báo về điện thoại | 195 |  |
| 31 | 5 tuần, 70 issue, 41 pull request: mọi thay đổi vào main bắt buộc qua PR và CI | 16 | Số issue và PR lúc chốt báo cáo (docs/son-report.md). Issue trễ giữ nguyên milestone cũ làm minh chứng tiến độ. |
| 32 | Hệ thống báo sự cố 18:10 về điện thoại sau khoảng 2 phút, với chi phí 2.14 USD | 25 |  |
| 33 | Tài liệu tham khảo | 2 |  |
