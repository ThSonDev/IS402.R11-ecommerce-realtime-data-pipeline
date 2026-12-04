"""Source lines on slides: original text (with repo paths) -> text for the audience. Originals go to Speaker Notes."""

SRC_MAP = {
    "Dữ liệu thật REES46, tháng 11/2019 · đếm theo phút, giờ UTC": "Dữ liệu thật REES46, tháng 11/2019 · đếm theo phút, giờ UTC",
    "Nguồn: docs/architecture.drawio.svg (số ①–⑬ là luồng dữ liệu, chữ A–E là điều khiển), docs/architecture.md.": "Sơ đồ kiến trúc do nhóm tự vẽ bằng draw.io; số ①–⑬ là luồng dữ liệu, chữ A–E là điều khiển.",
    "Không có IaaS (không máy ảo). Azure SQL PaaS, Entra ID SaaS; Grafana chạy máy cá nhân, ngoài cloud. Nguồn: docs/son-report.md mục 1.": "Không có IaaS (không máy ảo). Azure SQL là PaaS, Entra ID là SaaS; Grafana tự vận hành trên máy cá nhân, ngoài cloud.",
    "REES46, Kaggle mkechinov/ecommerce-behavior-data-from-multi-category-store. Dung lượng: docs/minh-report.md mục 1 (JSON ~637 byte/event, phát lại cả tháng).": "REES46, Kaggle mkechinov/ecommerce-behavior-data-from-multi-category-store. JSON ~637 byte/event, phát lại cả tháng.",
    "Nguồn: docs/producer-throughput.md (đo 1 TU, 1 máy, 1 buổi đo).": "Đo 1 đơn vị Event Hubs, 1 máy, 1 buổi đo.",
    "Nguồn: CLAUDE.md (giá japaneast 20/10/2026), docs/e2e-run.md.": "Giá Azure japaneast tại 20/10/2026; buổi chạy 22/11: gần 500,000 event.",
    "Trích và rút gọn từ stream/query.asaql. Mỗi FROM [events] là một receiver, tối đa 5 mỗi partition và consumer group, nên chỉ đọc một lần.": "Trích và rút gọn từ query Stream Analytics. Mỗi FROM [events] là một receiver, tối đa 5 mỗi partition và consumer group, nên chỉ đọc một lần.",
    "Mẫu nhỏ, đo trên kịch bản chèn có nhãn, buổi chạy 22/11. Bot: cửa sổ tumbling có thể chia đơn qua ranh giới phút. Nguồn: stream/query.asaql, docs/e2e-run.md, docs/thang-report.md.": "Mẫu nhỏ, đo trên kịch bản chèn có nhãn, buổi chạy 22/11. Bot: cửa sổ tumbling có thể chia đơn qua ranh giới phút.",
    "Nguồn: docs/event-time-policy.md; e2e 17/11 (76,790 event, 3,803 trễ, late-delay 50 s).": "Chạy ngày 17/11: 76,790 event, 3,803 trễ, mỗi event trễ 50 giây.",
    "Nguồn: warehouse/README.md, docs/architecture.md (Star schema), CLAUDE.md (giá Synapse serverless 6 USD/TB quét).": "Giá Synapse serverless 6 USD/TB quét (Azure Retail Prices API, 20/10/2026).",
    "Nguồn: docs/minh-report.md mục 1.3 (median 3 lần, DuckDB; Laptop 1 Ryzen 9, Synapse japaneast).": "Median 3 lần, DuckDB; Laptop 1 Ryzen 9, Synapse serverless japaneast.",
    "Cả hai đều theo phút vì Stream Analytics gom cửa sổ 1 phút; Grafana làm mới trang mỗi 5 giây. Nguồn: dashboards/grafana/README.md, METRICS.md.": "Cả hai đều theo phút vì Stream Analytics gom cửa sổ 1 phút; Grafana tự làm mới trang khi demo.",
    "Ảnh cắt từ video quay 24/11/2026 (1500×654): sẽ thay bằng ảnh chụp lại nếu có. Nguồn: dashboards/grafana/README.md.": "Ảnh chụp màn hình buổi demo 24/11/2026.",
    "Ảnh cắt từ video quay 24/11/2026. Nguồn: dashboards/grafana/dashboards/war-room.json.": "Ảnh chụp màn hình buổi demo 24/11/2026.",
    "Ảnh cắt từ video quay 24/11/2026. Nguồn: functions/README.md, docs/architecture.md mục Luồng cảnh báo.": "Ảnh chụp màn hình buổi demo 24/11/2026.",
    "Nguồn: dashboards/powerbi/METRICS.md mục 1. Giờ trong dữ liệu là UTC (giờ Việt Nam = UTC + 7).": "Giờ trong dữ liệu là UTC (giờ Việt Nam = UTC + 7).",
    "Ảnh chụp 23/11/2026. Nguồn: dashboards/powerbi/METRICS.md mục 4.": "Ảnh chụp 23/11/2026.",
    "Ảnh chụp 23/11/2026 (Tuấn). Đọc từ Synapse (mô hình sao) và bảng cảnh báo Azure SQL. Nguồn: dashboards/powerbi/METRICS.md mục 3.": "Ảnh chụp 23/11/2026. Đọc từ Synapse (mô hình sao) và bảng cảnh báo Azure SQL.",
    "Ảnh chụp 23/11/2026 (Tuấn). Nguồn: dashboards/powerbi/METRICS.md mục 3 và 5, docs/tuan-report.md.": "Ảnh chụp 23/11/2026.",
    "Thử bằng tài khoản thật: Thắng thuộc vai trò Shopee, Minh vai trò Tiki. Nguồn: docs/tuan-report.md.": "Thử bằng tài khoản thật: Thắng thuộc vai trò Shopee, Minh vai trò Tiki.",
    "Nguồn: docs/architecture.md mục IaC và CI/CD, .github/workflows/, CLAUDE.md mục Azure.": "Quy trình do nhóm tự dựng trên GitHub Actions và Terraform.",
    "Giá japaneast (Azure Retail Prices API, 20/10/2026). Nguồn: CLAUDE.md mục Chi phí, docs/son-report.md mục 2.": "Giá Azure japaneast (Azure Retail Prices API, 20/10/2026).",
    "Cost Management ~00:40 ngày 24/11/2026; chưa gồm buổi quay demo (số trễ 8–24 giờ). Ảnh gốc: docs/images/. Số liệu: docs/son-report.md mục 2.": "Ảnh chụp Azure portal khoảng 00:40 ngày 24/11/2026; chưa gồm buổi quay demo (số trễ 8–24 giờ).",
    "Trung thực về giới hạn: Event Hubs dùng SAS tách hai policy, Stream Analytics → Storage dùng account key (docs/architecture.md, mục D). Nguồn: docs/son-report.md mục 4.": "Trung thực về giới hạn: Event Hubs dùng SAS tách hai policy; Stream Analytics → Storage dùng account key.",
    "Số issue và PR lúc chốt báo cáo (docs/son-report.md). Issue trễ giữ nguyên milestone cũ làm minh chứng tiến độ.": "Số liệu lúc chốt báo cáo. Issue trễ giữ nguyên milestone cũ làm minh chứng tiến độ."
}
