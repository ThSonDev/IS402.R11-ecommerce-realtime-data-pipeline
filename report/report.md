---
university: ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH
school: TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN
faculty: KHOA HỆ THỐNG THÔNG TIN
author: Phạm Nguyễn Thanh Sơn – 23521360
author: Trần Tuấn Minh – 23520959
author: Vũ Ngọc Bảo Thắng – 23521435
author: Phạm Nguyễn Anh Tuấn – 23521726
type: BÁO CÁO ĐỒ ÁN
title: Phân tích dữ liệu luồng và trực quan lên Power BI – dữ liệu đơn hàng TMĐT (Tiki, Shopee, Lazada)
title_en: Streaming data analytics and Power BI visualization – e-commerce order data (Tiki, Shopee, Lazada)
program: MÔN ĐIỆN TOÁN ĐÁM MÂY – IS402.R11
advisor: ThS. HÀ LÊ HOÀI TRUNG
place_date: TP. HỒ CHÍ MINH, THÁNG 12/2026
doc_author: Nhóm IS402.R11
refs: refs.txt
profile: profile.json
---
<!--
Khung báo cáo. Dàn ý chi tiết (viết gì, lấy số từ đâu, hình nào): temp/report-outline.md.
Quy ước:
- Số: `,` hàng nghìn, `.` thập phân (67,501,979; 2.14 USD).
- Viết theo "nhóm", không theo tên người. Câu ngắn, ý chính trước, không khẳng định quá mức số đo cho phép.
- Chỉ sửa file này, không sửa tay file .docx (lần dựng sau sẽ mất).
- Mỗi ý lấy từ bên ngoài (giá, giới hạn, cơ chế dịch vụ) phải có [@key] trong refs.txt.
-->

#! LỜI CẢM ƠN

Trong suốt thời gian học tập và thực hiện đồ án môn Điện toán đám mây, sự quan tâm, định hướng và hỗ trợ nhiệt tình từ quý thầy cô chính là động lực to lớn giúp chúng em củng cố kiến thức chuyên môn, trau dồi kỹ năng thực hành và hoàn thành tốt các yêu cầu đặt ra.

Lời đầu tiên, chúng em xin gửi lời tri ân sâu sắc đến quý thầy cô Khoa Hệ thống Thông tin – Trường Đại học Công nghệ Thông tin, Đại học Quốc gia Thành phố Hồ Chí Minh đã tận tâm giảng dạy và truyền đạt cho chúng em nhiều kiến thức, kinh nghiệm thực tiễn giá trị trong suốt quá trình học tập tại trường.

Đặc biệt, chúng em xin bày tỏ lòng biết ơn chân thành đến thầy Hà Lê Hoài Trung – giảng viên phụ trách môn Điện toán đám mây. Nhờ sự hướng dẫn tận tình và những điều kiện thuận lợi mà thầy tạo ra, nhóm đã được tiếp cận các công nghệ đám mây tiên tiến và vận dụng hiệu quả kiến thức về xử lý dữ liệu, học máy cũng như triển khai hệ thống lên đám mây để hoàn thiện đề tài này.

Đồng thời, chúng em cũng xin cảm ơn tinh thần đoàn kết, sự phối hợp ăn ý và nỗ lực hết mình của tất cả thành viên trong nhóm để cùng nhau đạt được mục tiêu chung.

Dù đã dành nhiều tâm huyết nghiên cứu, song do quỹ thời gian và kinh nghiệm thực tế còn hạn chế, bài báo cáo khó tránh khỏi những thiếu sót nhất định. Chúng em rất mong nhận được những nhận xét, góp ý quý báu từ thầy và quý thầy cô để có thể rút kinh nghiệm và hoàn thiện hơn trong tương lai.

Một lần nữa, chúng em xin trân trọng cảm ơn thầy Hà Lê Hoài Trung cùng toàn thể quý thầy cô!

-> TP. Hồ Chí Minh, tháng 12 năm 2026

#! MỤC LỤC

[[TOC]]

#! DANH MỤC HÌNH

[[LOF]]

#! DANH MỤC BẢNG

[[LOT]]

#! DANH MỤC TỪ VIẾT TẮT

```abbr
ADLS | Azure Data Lake Storage
ASA | Azure Stream Analytics
CETAS | CREATE EXTERNAL TABLE AS SELECT
ETL | Extract, Transform, Load
FaaS | Function as a Service
GMV | Gross Merchandise Value
IaaS | Infrastructure as a Service
IaC | Infrastructure as Code
KPI | Key Performance Indicator
OIDC | OpenID Connect
PaaS | Platform as a Service
RLS | Row-Level Security
SaaS | Software as a Service
SU | Streaming Unit
TU | Throughput Unit
```

[[MAIN]]

#* TÓM TẮT

Nhóm dựng một trung tâm theo dõi Mega Sale real-time cho một thương hiệu điện tử giả định, bán trên Shopee, Lazada và Tiki. Dữ liệu là log hành vi thật REES46 tháng 11/2019 (67.5 triệu event, 1.19 GB Parquet). Nhóm thêm thông tin kiểu Việt Nam vào dữ liệu, phát lại thành luồng event, và chèn bốn kịch bản gian lận có nhãn: bot gom hàng, săn voucher, sai giá, sự cố thanh toán. Bộ dữ liệu có sẵn hai khoảng mất đơn thật, dài nhất khoảng 38 giờ từ ngày 14/11/2019, trong khi lượt xem vẫn chạy.

Producer gửi event vào Azure Event Hubs qua giao thức Kafka. Một query Azure Stream Analytics tính KPI theo từng phút, chạy bốn luật và ghi ra bảy đích: Power BI real-time, Azure SQL cho Grafana, Azure Functions để gửi cảnh báo Telegram, và data lake Parquet. Synapse serverless dựng lớp silver và lớp gold dạng star schema. Báo cáo Power BI bốn trang đọc lớp gold và phân quyền theo sàn, theo miền. Hạ tầng được viết bằng Terraform và chạy qua GitHub Actions, đăng nhập bằng OIDC.

Kết quả chính:

- Từ producer tới lúc Stream Analytics xử lý mất khoảng 250 ms (ước tính). KPI hiện trên dashboard sau 1 đến 3 phút, vì hệ thống cố ý chờ event trễ 60 giây.
- Ba luật đầu đạt precision và recall 100% trên các kịch bản có nhãn, báo trong vòng một phút. Luật 4 báo đúng đoạn mất đơn thật sau 1 phút 41 giây, nhưng bỏ sót sự cố giả lập làm đơn giảm 40%.
- Parquet nhỏ hơn CSV nén khoảng 58% và đọc nhanh hơn 1.9 đến 5 lần; với khoảng 1 GB, laptop vẫn nhanh hơn Synapse serverless.
- Tổng chi phí tháng 11/2026 là 2.347 USD trên budget 30 USD.

# GIỚI THIỆU BÀI TOÁN {#sec:intro}

## Bối cảnh {#sec:context}

Bộ dữ liệu nhóm dùng có một sự cố thật. Ngày 14/11/2019, từ khoảng 18:10 UTC (purchase cuối cùng lúc 18:09:37), cửa hàng không còn đơn mua nào. Số đơn mỗi phút rơi về 0 và nằm ở 0 khoảng 38 giờ, tới 08:32 ngày 16/11. Trong lúc đó lượt xem vẫn đều, khoảng 150,000 đến 340,000 lượt mỗi giờ. Đoạn thứ hai dài khoảng 12 giờ, từ 15:34 ngày 16/11 đến 03:43 ngày 17/11. Dữ liệu không ghi nguyên nhân, nên nhóm không đoán; nhóm chỉ dùng hiện tượng này để thử hệ thống.

![Lượt xem và đơn mua mỗi phút quanh sự cố 14/11/2019](../slides/img/charts/eda-incident-14-11.png){#fig:incident width=14}

Trên @fig:incident, hai đường tách nhau: lượt xem giảm rồi hồi lại, còn đơn mua nằm ở 0 sau 18:10. Ai chỉ đọc báo cáo cuối ngày thì sáng hôm sau mới biết. Trong đợt sale, mỗi phút không có đơn có thể là doanh thu bị mất. Vì vậy câu hỏi đầu tiên của đồ án rất cụ thể: làm sao biết sự cố như thế trong vài phút, không phải vài giờ.

## Bài toán và loại bài toán {#sec:problem}

Bài toán là một trung tâm theo dõi Mega Sale real-time cho một thương hiệu điện tử giả định, bán cùng lúc trên Shopee, Lazada và Tiki. Hệ thống có ba nhóm người dùng, mỗi nhóm cần xem một kiểu (@tbl:users).

Table: Người dùng của hệ thống và nhu cầu {#tbl:users widths=4,7,5}
| Người dùng | Cần biết | Xem ở đâu |
|---|---|---|
| Đội vận hành (war room) | Đơn mỗi phút, độ trễ pipeline, cảnh báo gian lận và sự cố | Grafana, tin nhắn Telegram |
| Ban giám đốc, kinh doanh | GMV, số đơn, phễu mua hàng, sản phẩm bán chạy | Power BI (real-time và lịch sử) |
| Quản lý từng sàn, từng miền | Chỉ số liệu của sàn hoặc miền mình phụ trách | Power BI App, có phân quyền theo dòng |

Rubric chia bài toán thành bốn nhóm: thu thập, xử lý, lưu trữ và trực quan. Đồ án có đủ cả bốn. Phần chính là xử lý luồng: dữ liệu đến đâu tính đến đó, theo từng cửa sổ một phút (@tbl:problem-type).

Table: Bài toán theo bốn nhóm của rubric {#tbl:problem-type widths=3,8,5}
| Nhóm | Phần việc trong đồ án | Thành phần chính |
|---|---|---|
| Thu thập | Phát lại log thành luồng event JSON, gửi lên cloud | Producer Python, Event Hubs |
| Xử lý (chính) | KPI theo phút, bốn luật phát hiện gian lận và sự cố | Stream Analytics, Functions |
| Lưu trữ | Lưu event thô dạng Parquet, KPI và cảnh báo cho vận hành | ADLS Gen2, Synapse serverless, Azure SQL |
| Trực quan | Dashboard vận hành, dashboard real-time, báo cáo lịch sử bốn trang | Grafana, Power BI |

Ngoài số liệu bán hàng, hệ thống canh bốn rủi ro hay gặp trong ngày sale. Mỗi rủi ro có đúng một luật (@tbl:risks). Nhóm chỉ làm bốn luật này để đo được từng luật đúng đến đâu.

Table: Bốn rủi ro và luật tương ứng {#tbl:risks widths=3,7,4,2}
| Rủi ro | Biểu hiện và thiệt hại | Luật (`rule_name`) | Mục |
|---|---|---|---|
| Bot gom hàng | Một tài khoản đặt hàng loạt đơn trong một phút để gom hàng giá sale; khách thật hết hàng | `bot` | 1 |
| Săn voucher | Nhiều tài khoản mới trên cùng một thiết bị cùng dùng voucher người mới; mất tiền khuyến mãi | `multi_account` | 2 |
| Sai giá | Sản phẩm bị cấu hình giá thấp hơn nhiều so với giá thường bán; bán lỗ từng đơn | `price_glitch` | 3 |
| Sự cố thanh toán | Số đơn mỗi phút tụt đột ngột trong khi lượt xem vẫn bình thường; mất doanh thu từng phút | `payment_outage` | 4 |

## Mục tiêu và câu hỏi nghiên cứu {#sec:questions}

Mục tiêu là dựng một pipeline chạy thật trên Azure. Pipeline nhận luồng event, tính KPI theo phút, chạy bốn luật, gửi cảnh báo và lưu lịch sử cho báo cáo có phân quyền. Mỗi phần phải đo được bằng số. Nhóm đặt ba câu hỏi để định hướng việc đo:

1. Pipeline trên cloud phát hiện bốn loại sự cố nhanh đến đâu và đúng đến đâu (độ trễ, precision và recall)?
2. Nên lưu dữ liệu thế nào để đọc lại lịch sử nhanh và rẻ (định dạng file, phân vùng, laptop so với cloud)?
3. Chạy hệ thống này trên tài khoản Azure for Students tốn bao nhiêu và vướng những giới hạn nào?

Ba câu hỏi được trả lời bằng số ở @sec:conclusion.

## Dữ liệu {#sec:data}

### Nguồn và loại dữ liệu

Dữ liệu hành vi lấy từ bộ REES46 tháng 11/2019 trên Kaggle [@rees46; @rees46-platform]. Đây là log thật của một cửa hàng online bán nhiều ngành hàng. Mỗi dòng là một hành động `view`, `cart` hoặc `purchase`, có 9 cột: thời điểm, loại event, mã sản phẩm, mã và tên danh mục, thương hiệu, giá (USD), mã người dùng, mã phiên. Theo rubric, đây là loại Dataset. Nhóm không có nguồn đơn hàng thật, nên phát lại bộ dữ liệu thành luồng event và giữ đúng nhịp thời gian gốc.

Dữ liệu đi vào pipeline gồm ba phần:

- Hành vi thật của REES46: ai xem, thêm giỏ, mua sản phẩm nào, lúc nào.
- Thông tin kiểu Việt Nam do nhóm giả lập: sàn bán (Shopee 60%, Lazada 30%, Tiki 10%), 34 tỉnh thành sau sắp xếp năm 2025 (chọn theo dân số), thiết bị, tài khoản mới (3%), cách thanh toán, voucher (20% số đơn) và giá VND theo tỷ giá cố định 25,850 VND/USD. Các giá trị này sinh bằng hàm băm có seed, nên chạy lại vẫn ra y hệt.
- Kịch bản gian lận do nhóm chèn vào, có nhãn `is_fraud` và `scenario`, và một phần event cố ý gửi trễ (`is_late`). Nhãn chỉ dùng để chấm điểm luật.

Sau bước này, mỗi event là một bản ghi JSON 22 trường. Cấu trúc đầy đủ và một event mẫu nằm ở @sec:contract.

### Kích thước dữ liệu

Kích thước dữ liệu nằm ở @tbl:data-size. Bản gốc ở mức GB. Nếu phát lại cả tháng dưới dạng JSON, khoảng 43 GB sẽ đi qua pipeline.

Table: Kích thước bộ dữ liệu REES46 tháng 11/2019 {#tbl:data-size widths=7,9}
| Đại lượng | Giá trị |
|---|---|
| Số dòng | 67,501,979; còn 67,401,460 sau khi bỏ 100,519 dòng trùng |
| Người dùng, phiên, sản phẩm, thương hiệu | 3,696,117; 13,776,050; 190,662; 4,201 |
| `view` / `cart` / `purchase` | 94.15% / 4.49% / 1.36% |
| CSV nén gzip (file gốc) | 2.86 GB |
| JSON Lines nén gzip | 3.30 GB |
| Parquet nén Zstandard | 1.19 GB |
| Event JSON sau làm giàu | khoảng 637 byte mỗi event, khoảng 43 GB cho cả tháng |
| Tốc độ phát theo nhịp gốc | trung bình 26.5 event/s, đỉnh 243 event/s |

Bộ dữ liệu hợp với bài toán vì hai lý do. Một là có đợt sale thật từ 15 đến 17/11: riêng ngày 17/11 có khoảng 185 nghìn purchase, gấp khoảng 8 lần ngày thường. Hai là có hai khoảng mất đơn đã nói ở @sec:context. Cả hai thấy rõ trên @fig:month.

![Số purchase theo giờ trong tháng 11/2019](../slides/img/charts/eda-purchases-month.png){#fig:month width=13}

Trước khi phát lại phải xử lý vài chỗ: 100,519 dòng trùng hoàn toàn, 188,088 dòng giá bằng 0 (chỉ ở `view` và `cart`), 32.44% dòng thiếu danh mục, 13.66% thiếu thương hiệu. Thời gian chỉ chính xác đến giây, nên các event cùng giây được xếp theo thứ tự view, cart, purchase.

### Máy thường và hệ thống cloud {#sec:laptop-cloud}

Để so máy thường với cloud, nhóm chạy cùng một truy vấn trên cả file Parquet 1.19 GB. Truy vấn gom theo ngày và loại event, đếm event, đếm người dùng khác nhau và cộng doanh thu. Nơi nào cũng ra cùng kết quả (89 dòng, 67,501,979 event, doanh thu 275,194,890.50 USD). Thời gian là trung vị của 3 lần, sau một lần chạy làm nóng (@tbl:laptop-cloud).

Table: Cùng một truy vấn trên laptop và Synapse serverless {#tbl:laptop-cloud widths=7,4,5}
| Nơi chạy | Cấu hình | Thời gian |
|---|---|---:|
| Laptop 1 (Ryzen 9 7945HX, DuckDB) | 32 luồng | 0.56 s |
| Laptop 1 | 4 luồng | 1.66 s |
| Laptop 1 | 1 luồng | 7.11 s |
| Laptop 2 (Core i7-11800H, DuckDB) | 16 luồng | 2.37 s |
| Synapse serverless, japaneast | tự co giãn | 86.6 s (lần đầu 102.3 s) |

![Thời gian cùng truy vấn trên laptop và Synapse](../slides/img/charts/benchmark-laptop-synapse.png){#fig:laptop-cloud width=11}

Kết quả ngược với điều nhiều người nghĩ: với khoảng 1 GB, laptop nhanh hơn Synapse serverless khoảng 36 lần (2.37 s so với 86.6 s), như trên @fig:laptop-cloud. Mỗi lần chạy, Synapse chỉ quét 330 MB vì Parquet cho đọc đúng 4 cột cần dùng. Nhưng Synapse lại chuyển 1,488 MB dữ liệu qua lại giữa các node. Nhóm cho rằng phép đếm người dùng khác nhau buộc Synapse chia lại dữ liệu, cộng thêm thời gian khởi động truy vấn phân tán. Nhóm chưa kiểm giả thuyết này bằng một truy vấn không có phép đếm khác nhau.

Ở cỡ dữ liệu này, một máy mạnh chạy một lần nhanh hơn. Cloud có lợi ở chỗ khác:

- Không phải mua và giữ máy. Mỗi lần tổng hợp cả tháng trên Synapse tốn khoảng 0.011 USD.
- Hệ thống chạy liên tục, nhận dữ liệu từ xa, không cần máy của thành viên nào phải bật.
- Nhiều người (Power BI, bốn thành viên) cùng đọc một nguồn dữ liệu.
- Khi dữ liệu lớn hơn RAM và ổ đĩa của một máy (phát lại cả tháng đã khoảng 43 GB JSON), nhóm kỳ vọng truy vấn vẫn chạy mà không phải sửa. Điều này chưa được kiểm với dữ liệu vượt RAM.

Cách đo chi tiết và các tối ưu lưu trữ khác nằm ở @sec:storage.

## Các thành phần cloud và mô hình dịch vụ {#sec:service-models}

Nhóm xếp các thành phần theo ba mô hình dịch vụ của NIST [@nist800145], cộng thêm FaaS (serverless theo hàm). Không có thành phần nào là IaaS: đồ án không tạo máy ảo, nên không phải cài hệ điều hành hay vá máy chủ (@tbl:services).

Table: Các thành phần sử dụng theo mô hình dịch vụ {#tbl:services widths=5,2,9}
| Thành phần | Nhóm | Vai trò trong hệ thống |
|---|---|---|
| Azure Event Hubs (Standard, 1 TU) | PaaS | Nhận event từ producer qua giao thức Kafka, giữ luồng cho Stream Analytics đọc |
| Azure Stream Analytics (1/3 SU) | PaaS | Chạy một query SQL theo cửa sổ thời gian: KPI, bốn luật, đo độ trễ |
| Azure Data Lake Storage Gen2 | PaaS | Data lake: event thô Parquet, KPI, dữ liệu tham chiếu |
| Synapse serverless SQL pool | PaaS | Truy vấn file Parquet trong lake, tạo view silver và gold cho Power BI |
| Azure SQL Database (free offer) | PaaS | Lưu KPI, cảnh báo, độ trễ cho Grafana và trang cảnh báo của Power BI |
| Azure Functions (Consumption) | FaaS | Gộp cảnh báo thành một tin và gửi Telegram |
| Power BI service | SaaS | Dashboard real-time, báo cáo lịch sử, RLS, App |
| Microsoft Entra ID | SaaS | Đăng nhập, phân quyền, danh tính cho CI và Grafana |
| GitHub (repo, Actions, Projects) | SaaS | Mã nguồn, CI/CD, issue và kanban |
| Cost Management, Budget | SaaS | Theo dõi chi phí, cảnh báo ngân sách |
| Telegram Bot API | SaaS | Kênh nhận cảnh báo của đội vận hành |
| Terraform | Công cụ | Khai báo hạ tầng; chạy trên máy hoặc runner GitHub, không phải dịch vụ cloud |
| Grafana OSS | Ngoài cloud | Dashboard vận hành, chạy trên máy cá nhân, đọc Azure SQL |

Một số thành phần cần giải thích thêm về cách xếp nhóm. Synapse serverless tính tiền theo dữ liệu quét, giống cách tính của FaaS, nhưng nó là engine truy vấn do Azure quản lý, nên nhóm xếp vào PaaS. Event Hubs là PaaS vì namespace bị tính tiền theo giờ tồn tại, kể cả khi không có event [@ms-eh-scale; @ms-retail-prices]. Có tài liệu xếp lưu trữ vào IaaS; nhóm xếp ADLS Gen2 vào PaaS vì chỉ dùng API và quyền, không quản lý đĩa. Grafana là ngoại lệ có chủ ý: chạy trên máy cá nhân để tiết kiệm chi phí, không phải dịch vụ cloud. Các mô hình dịch vụ được giải thích ở @sec:theory.

## Phạm vi và phân công {#sec:scope}

Phạm vi đồ án:

- Làm: KPI theo phút, đúng bốn luật ở @tbl:risks, cảnh báo qua Telegram, báo cáo lịch sử bốn trang, phân quyền theo sàn và miền, đo throughput, độ trễ, chi phí.
- Không làm: bắt boom hàng COD, luật thứ năm, huấn luyện mô hình học máy. Các luật chỉ dùng ngưỡng và hàm phát hiện bất thường có sẵn của Stream Analytics.

Nhóm có bốn người. Mỗi người lo một phần của pipeline và là người duyệt chính cho thư mục mã nguồn của phần đó (@tbl:team).

Table: Phân công công việc {#tbl:team widths=5,11}
| Thành viên | Phụ trách |
|---|---|
| Phạm Nguyễn Thanh Sơn (nhóm trưởng) | Kiến trúc, hạ tầng Terraform, CI/CD, phân quyền, chi phí, Grafana, Function cảnh báo, buổi chạy tổng và đo độ trễ theo region, ghép báo cáo |
| Trần Tuấn Minh | Chuẩn bị dữ liệu, producer và làm giàu dữ liệu, kịch bản gian lận, đo throughput, đánh giá precision và recall |
| Vũ Ngọc Bảo Thắng | Query Stream Analytics, bốn luật, xử lý event time, view silver và gold trên Synapse, tối ưu lưu trữ |
| Phạm Nguyễn Anh Tuấn | Power BI: dashboard real-time, báo cáo bốn trang, RLS, Power BI App, bố cục điện thoại |

# CƠ SỞ LÝ THUYẾT {#sec:theory}

## Điện toán đám mây và mô hình dịch vụ {#sec:theory-cloud}

Theo NIST, điện toán đám mây có năm đặc tính chính, ba mô hình dịch vụ và bốn mô hình triển khai [@nist800145]. Năm đặc tính là: tự phục vụ theo nhu cầu, truy cập qua mạng, gộp tài nguyên, co giãn nhanh và dịch vụ được đo lường. Ba mô hình dịch vụ khác nhau ở chỗ người dùng còn phải tự lo phần nào:

- **IaaS**: nhà cung cấp lo máy và mạng; người dùng quản lý hệ điều hành, runtime và ứng dụng.
- **PaaS**: nhà cung cấp lo thêm hệ điều hành và runtime; người dùng chỉ cấu hình dịch vụ và viết ứng dụng.
- **SaaS**: người dùng dùng phần mềm hoàn chỉnh qua web.

**FaaS** là một dạng *serverless*: người dùng chỉ nộp hàm, nền tảng tự cấp tài nguyên khi có sự kiện và tính tiền theo lần chạy [@ms-func-plan]. Ở mô hình nào thì dữ liệu và danh tính vẫn do người dùng lo [@ms-shared-resp]. Vì thế nhóm vẫn phải tự thiết kế phân quyền, dù không quản lý máy chủ nào (@sec:security).

Đặc tính dịch vụ được đo lường quyết định cách nhóm vận hành. Mỗi dịch vụ tính tiền theo một thứ khác nhau: Event Hubs theo giờ tồn tại [@ms-eh-scale], Stream Analytics theo giờ có streaming unit, Synapse serverless theo dữ liệu quét, Functions theo lần chạy. Nên cách tiết kiệm cũng khác: hủy Event Hubs, dừng Stream Analytics, quét ít dữ liệu hơn (@sec:cost). Từng thành phần thuộc mô hình nào nằm ở @sec:service-models.

## Định dạng lưu trữ {#sec:theory-storage}

Nhóm dùng ba định dạng, khác nhau ở cách sắp dữ liệu (@tbl:formats-theory).

Table: So sánh ba định dạng dữ liệu {#tbl:formats-theory widths=2,4,4,4,4}
| Định dạng | Tổ chức | Ưu điểm | Nhược điểm | Nhóm dùng ở |
|---|---|---|---|---|
| JSON | Theo dòng, tự mô tả | Dễ đọc, có trường tùy chọn, lồng nhau | Lặp tên trường ở mỗi bản ghi, phải phân tích chuỗi khi đọc | Event gửi vào Event Hubs |
| CSV | Theo dòng, không schema | Gọn, tương thích rộng | Không mang kiểu dữ liệu, bên đọc phải biết trước cột | Dữ liệu tham chiếu giá, tỉnh |
| Parquet | Theo cột, có schema | Đọc đúng cột cần, nén tốt, có thống kê | Ghi nhiều file nhỏ thì kém hiệu quả | Data lake |

Một file Parquet chia dữ liệu thành các **row group**. Mỗi row group có một **column chunk** cho từng cột, và mỗi column chunk lại chia thành các **page** [@parquet-concepts]. Metadata nằm ở **footer** cuối file, ghi sau dữ liệu để file ghi được trong một lượt [@parquet-docs]. Footer lưu thống kê cho từng column chunk [@parquet-pageindex]. Engine đọc footer trước, biết cần đọc cột nào, row group nào, rồi bỏ qua phần còn lại. Dữ liệu trong một cột cùng kiểu và hay lặp (ví dụ cột `event_type` chỉ có ba giá trị). Vì vậy mã hóa từ điển, mã hóa độ dài chạy (RLE) và codec như Zstandard nén được nhiều [@parquet-encodings; @parquet-compression]. Số đo thực tế nằm ở @sec:storage.

![Parquet so với CSV, JSON trên dữ liệu cả tháng](figs/parquet-layout.png){#fig:parquet width=15}

@fig:parquet gom các tính chất này cùng số đo của nhóm. Thời gian đo trên cả tháng (67,501,979 dòng), lấy trung vị 3 lần, trên laptop Intel Core i3-1220P chạy DuckDB 4 luồng. Số CETAS là phép thử trên 1 giờ dữ liệu. Chi tiết ở @sec:storage.

**Data lake** là chỗ lưu file thô giá rẻ, nhiều engine cùng đọc được. Azure Data Lake Storage Gen2 là Blob Storage có bật *hierarchical namespace* (không gian tên phân cấp): file nằm trong cây thư mục thật, không chỉ là tiền tố trong tên blob [@ms-adls]. Nhờ vậy có thể chia dữ liệu theo đường dẫn, ví dụ `raw_archive/yyyy/MM/dd/HH`. Khi truy vấn lọc theo thư mục, engine chỉ mở file trong thư mục khớp. Cách này gọi là **partition pruning** (tỉa phân vùng). Synapse serverless làm được việc này qua hàm `filepath()` [@ms-synapse-bp].

Mỗi file tốn một lần mở và một lần đọc footer. Nhiều file nhỏ vì thế chậm hơn ít file lớn. Microsoft khuyến nghị file cho serverless SQL pool nên từ 100 MB đến 10 GB [@ms-synapse-bp]. Stream Analytics ghi file theo lô nhỏ, nên nhóm thử gộp file bằng CETAS, lệnh tạo bảng ngoài và ghi kết quả truy vấn ra storage [@ms-cetas].

Kiến trúc **medallion** chia dữ liệu trong lake thành ba lớp theo độ sạch: bronze là dữ liệu thô, silver đã kiểm và làm sạch, gold đã làm giàu và dùng ngay cho báo cáo [@ms-medallion]. Nhóm dùng ba lớp này ở @sec:star.

## Xử lý luồng dữ liệu {#sec:theory-stream}

### Batch và stream

Xử lý theo lô (*batch*) chạy trên dữ liệu đã thu xong, có điểm đầu điểm cuối, nên phải chờ hết lô mới có kết quả. Xử lý luồng (*stream*) chạy liên tục trên dữ liệu không có điểm kết thúc, và cho kết quả ngay khi mỗi cửa sổ thời gian đóng. Muốn biết sự cố trong vài phút thì xử lý luồng phù hợp hơn.

Kiến trúc **Lambda** chạy song song một đường batch và một đường stream, rồi ghép kết quả. Kiến trúc **Kappa** của Kreps chỉ giữ đường xử lý luồng; muốn tính lại thì phát lại log [@kreps-kappa]. Hệ thống của nhóm gần với Kappa: mọi phép tính real-time nằm trong một query Stream Analytics. Phần lịch sử không phải đường batch thứ hai tính lại cùng chỉ số. Nó chỉ là các view đọc lại event thô do chính query đó ghi ra.

### Publish/subscribe và log phân vùng

Kafka và Event Hubs dùng cùng một mô hình: log chia phân vùng [@kafka-intro; @kafka-docs; @ms-eh-features]. Bên gửi ghi event vào một **topic** (event hub). Topic chia thành nhiều **partition**. Mỗi partition là một log chỉ ghi thêm vào cuối, mỗi event có một **offset** tăng dần. Event cùng **partition key** luôn vào cùng partition, nên giữ đúng thứ tự theo khóa đó. Bên đọc thuộc các **consumer group**. Mỗi group có vị trí đọc riêng, nên nhiều ứng dụng đọc cùng một luồng mà không ảnh hưởng nhau. Event Hubs hỗ trợ giao thức Kafka: client Kafka chỉ cần đổi cấu hình kết nối là gửi được lên Event Hubs [@ms-eh-kafka]. Nhóm dùng `user_id` làm partition key để giữ thứ tự event của từng người cho luật bot, và làm với Kafka local trước khi lên cloud (@sec:etl).

### Thời gian trong xử lý luồng

Một event có ba mốc thời gian: **event time** là lúc sự việc xảy ra, **ingestion time** là lúc hệ thống nhận (`EventEnqueuedUtcTime` của Event Hubs), **processing time** là lúc engine xử lý. Vì mạng và thiết bị, event có thể đến trễ hoặc sai thứ tự. Nếu gom theo giờ đến, event xảy ra cuối phút N mà đến ở phút N+1 sẽ bị tính sai phút, và không có lỗi nào báo ra.

Stream Analytics dùng `TIMESTAMP BY` để chọn event time; nếu không khai báo thì tính theo giờ đến [@ms-asa-time]. Hai tham số quyết định chờ bao lâu: **late-arrival tolerance** (mặc định 5 giây) cho event đến trễ so với event time, và **out-of-order tolerance** (mặc định 0) cho event sai thứ tự. Event quá mức chờ bị xử lý theo chính sách Adjust (đổi timestamp về mốc còn nhận được) hoặc Drop (bỏ đi). Chờ càng lâu thì kết quả càng đúng nhưng ra càng chậm. Nhóm chọn 60/60 giây và Adjust để tính đúng event trễ 50 giây; cái giá về thời gian được bàn ở @sec:latency.

![Event time và event đến trễ](figs/event-time.png){#fig:event-time width=15}

@fig:event-time vẽ một event của phút N đến trễ sang phút N+1, và cách mức chờ 60 giây giữ nó ở đúng phút.

### Cửa sổ thời gian

Muốn gom trên luồng thì phải gắn với một cửa sổ thời gian. Stream Analytics có năm loại cửa sổ, kết quả ra ở cuối mỗi cửa sổ [@ms-asa-windows]:

- **Tumbling**: các khoảng cố định liền nhau, không chồng lấn; mỗi event thuộc đúng một cửa sổ. Nhóm dùng cho KPI và luật 1, 3, 4.
- **Hopping**: các khoảng cố định nhảy theo bước ngắn hơn độ dài, nên chồng lên nhau; một event thuộc nhiều cửa sổ. Nhóm dùng cửa sổ 10 phút, bước 1 phút cho luật 2.
- **Sliding**: chỉ xuất kết quả khi nội dung cửa sổ thay đổi, tức khi có event vào hoặc ra.
- **Session**: gom các event gần nhau, cửa sổ kéo dài tới khi im lặng quá một khoảng cho trước.
- **Snapshot**: gom các event có cùng timestamp.

Điểm yếu của tumbling là ranh giới cố định: một nhóm event nằm vắt qua ranh giới sẽ bị cắt làm đôi. Đây là lý do luật 2 bỏ sót ở lượt chạy đầu, và luật 1 cũng có rủi ro này (@sec:eval).

### Join với dữ liệu tham chiếu

**Dữ liệu tham chiếu** (*reference data*) là bảng ít thay đổi. Stream Analytics nạp nó vào bộ nhớ để join với luồng cho nhanh; cỡ tối đa tùy số streaming unit [@ms-asa-refdata]. Nhóm dùng bảng giá tham chiếu 189,284 sản phẩm cho luật 3.

### Phát hiện bất thường trên chuỗi thời gian

`AnomalyDetection_SpikeAndDip` là hàm có sẵn của Stream Analytics. Nó tìm điểm tăng vọt hoặc tụt bất thường trong một chuỗi số. Bên dưới là thuật toán ước lượng mật độ nhân thích nghi (*adaptive kernel density estimation*) [@ms-asa-anomaly]. Hàm nhận ba tham số: độ tin cậy (càng cao càng ít cảnh báo), số điểm lịch sử để học, và chế độ (`spikes`, `dips` hoặc cả hai). Hàm trả về điểm bất thường và cờ `IsAnomaly`. Khi cửa sổ chưa đủ điểm, Stream Analytics tự điền giá trị thiếu [@ms-asa-anomaly-overview], nên điểm lúc mới chạy chưa đáng tin. Tài liệu không ghi cần tối thiểu bao nhiêu điểm; nhóm tự chọn chặn cảnh báo 10 phút đầu bằng `LAG` (@sec:rules).

### Ngữ nghĩa giao nhận

Stream Analytics bảo đảm giao output ít nhất một lần (**at-least-once**) [@ms-asa-output]. Nghĩa là một bản ghi có thể bị ghi hai lần khi job thử lại. Khi output lỗi, mặc định là thử lại đến khi được [@ms-asa-errpolicy]. Vì vậy lớp silver phải loại trùng theo `event_id`, và Function phải chặn cảnh báo lặp theo luật và đối tượng (@sec:alert-flow).

## Mô hình dữ liệu chiều {#sec:theory-dim}

Hệ thống giao dịch (**OLTP**) làm cho nhiều lần ghi nhỏ, dữ liệu chuẩn hóa để khỏi lặp. Hệ thống phân tích (**OLAP**) làm cho các truy vấn đọc lớn, gom và lọc theo nhiều chiều. Event phẳng của nhóm không hẳn thuộc loại nào: dòng nào cũng lặp lại thông tin sản phẩm, lại thiếu tên tỉnh, miền. Báo cáo đọc thẳng bảng phẳng vẫn chạy, nhưng khó lọc theo cấp và không có chỗ gắn phân quyền theo miền.

Mô hình chiều của Kimball chia dữ liệu phân tích thành hai loại bảng [@kimball-dwt]:

- Bảng **fact** ghi các sự việc đo được. Mỗi bảng fact có một **grain**, tức nói rõ một dòng là gì. Số đo cộng được theo mọi chiều (*additive*), như doanh thu, là loại dễ dùng nhất.
- Bảng **dimension** chứa bối cảnh: ai, cái gì, ở đâu, khi nào, bằng cách nào. Đây là các cột để lọc và gom nhóm trong báo cáo.

**Star schema** đặt bảng fact ở giữa; mỗi dimension là một bảng nối thẳng vào fact. **Snowflake schema** tách dimension tiếp thành nhiều bảng theo cấp, ví dụ sản phẩm, danh mục cấp 2, danh mục cấp 1. Star ít phép nối hơn và là mô hình Power BI khuyến nghị: người dựng mô hình phải xếp mỗi bảng là fact hoặc dimension, và bộ lọc đi từ dimension xuống fact [@ms-pbi-star].

Khóa của dimension có hai cách chọn. **Khóa tự nhiên** là mã có sẵn trong nghiệp vụ (mã sản phẩm, mã tỉnh). **Khóa thay thế** (*surrogate key*) là số nguyên do kho dữ liệu tự sinh, không dính tới mã nghiệp vụ. Nó cần khi phải giữ lịch sử thay đổi, hoặc khi gộp nhiều nguồn có mã trùng. Khi thông tin của dimension đổi, **slowly changing dimension** type 1 ghi đè giá trị cũ, còn type 2 thêm dòng mới để giữ lịch sử. Nhóm chọn cách nào và vì sao nằm ở @sec:flat-star.

## Đánh giá bộ phát hiện {#sec:theory-eval}

Để chấm một luật, ta dùng **ma trận nhầm lẫn**: gian lận và bị báo (TP), không gian lận mà bị báo (FP), gian lận mà bị bỏ sót (FN). Từ đó:

- **Precision** = TP / (TP + FP): trong các cảnh báo, bao nhiêu phần đúng. Precision thấp thì đội trực mất thời gian vì báo nhầm.
- **Recall** = TP / (TP + FN): trong các ca gian lận, bắt được bao nhiêu phần. Recall thấp thì có thiệt hại mà không ai biết.

Ví dụ: ở lượt chạy đầu, luật 2 báo đúng một thiết bị, không báo nhầm, nhưng bỏ sót thiết bị thứ hai. Precision là 1/1 = 100%, recall là 1/2 = 50%.

Muốn tính hai chỉ số này phải có **ground truth** (nhãn đúng). Dữ liệu thật không có nhãn gian lận, nên nhóm tự chèn gian lận và gắn nhãn `is_fraud`, `scenario` lên chính event được chèn. Nhãn chỉ dùng để chấm, luật không được đọc nhãn; nếu luật đọc nhãn thì kết quả 100% không còn ý nghĩa. Với sự cố thanh toán, kịch bản bỏ bớt event chứ không thêm, nên nhãn là một khoảng thời gian ghi ở file riêng.

Mỗi luật báo trên một loại đối tượng, nên chấm theo đơn vị khác nhau: luật 1 theo người dùng, luật 2 theo thiết bị, luật 3 theo sản phẩm, luật 4 theo khoảng thời gian sự cố. Một đối tượng có thể ra nhiều dòng cảnh báo (luật 2 dùng cửa sổ hopping), nhưng chỉ tính một lần. Kết quả nằm ở @sec:eval.

## Các dịch vụ cloud sử dụng {#sec:theory-services}

@tbl:svc-detail tóm tắt từng dịch vụ: khái niệm chính, giới hạn và giá, cấu hình nhóm chọn. Giá lấy từ Azure Retail Prices API cho region japaneast, tra ngày 04/12/2026 [@ms-retail-prices].

Table: Các dịch vụ cloud, giới hạn và cấu hình của nhóm {#tbl:svc-detail widths=3,6,5,5}
| Dịch vụ | Khái niệm chính | Giới hạn, giá | Nhóm chọn |
|---|---|---|---|
| Event Hubs | Namespace chứa các event hub; partition, consumer group, SAS policy; endpoint Kafka [@ms-eh-features; @ms-eh-kafka] | 1 TU: vào 1 MB/s hoặc 1,000 event/s, ra 2 MB/s hoặc 4,096 event/s [@ms-eh-scale]; tối đa 32 partition và 20 consumer group ở Standard [@ms-eh-quotas]; 0.03 USD/TU-giờ, 0.028 USD mỗi triệu event [@ms-eh-pricing; @ms-retail-prices] | Standard 1 TU, 4 partition, 1 consumer group cho Stream Analytics, hai policy chỉ gửi và chỉ nghe |
| Stream Analytics | Job gồm input, query SQL, output; `TIMESTAMP BY`; reference input; managed identity | Tính theo giờ, theo số SU tối đa trong giờ; 0.4344 USD/SU-giờ [@ms-asa-pricing; @ms-retail-prices] | StandardV2, 1/3 SU (khoảng 0.145 USD/giờ), một query bảy output |
| ADLS Gen2 | Storage account, container, hierarchical namespace [@ms-adls] | Tính theo dung lượng và số thao tác đọc, ghi | Container `reference`, `lake`, `synapse` |
| Synapse serverless SQL pool | Truy vấn file trong lake bằng T-SQL, `OPENROWSET`, view, CETAS [@ms-synapse-serverless] | Chỉ tính theo dữ liệu xử lý: 6 USD/TB [@ms-retail-prices] | Chỉ serverless; không tạo dedicated pool |
| Azure SQL Database | Free offer, serverless, tự tạm dừng; chỉ đăng nhập Entra | 100,000 vCore-giây, 32 GB dữ liệu mỗi tháng; tự tạm dừng sau 15 phút không dùng [@ms-sql-free] | Bảng KPI, cảnh báo, độ trễ |
| Azure Functions | Hàm chạy theo trigger HTTP; gói Consumption | Miễn phí 1,000,000 lần chạy và 400,000 GB-giây mỗi tháng [@ms-func-pricing]; Linux Consumption là gói cũ, ngừng ngày 30/09/2028, Microsoft khuyến nghị Flex Consumption [@ms-func-plan] | Linux Consumption, Python 3.12, một hàm gửi Telegram |
| Power BI service | Semantic model, report, dashboard, streaming dataset, workspace, App [@ms-pbi-app], RLS [@ms-pbi-rls], mobile layout [@ms-pbi-mobile] | Streaming dataset ngừng tạo mới từ 31/10/2027 [@ms-pbi-streaming]; Pro dùng thử | Workspace chung, App cho người xem, 6 vai trò RLS |
| Entra ID, RBAC, managed identity | Danh tính, vai trò theo phạm vi; managed identity bỏ việc quản lý secret [@ms-entra-mi] | | SQL và Synapse chỉ đăng nhập Entra; Stream Analytics ghi SQL bằng managed identity |
| Cost Management, Budget | Phân tích chi phí theo dịch vụ, ngày; cảnh báo ngân sách | Dữ liệu trễ tới 72 giờ với gói trả theo mức dùng [@ms-cost-mgmt] | Budget 30 USD/tháng, cảnh báo 50/80/100% |
| Terraform | Hạ tầng dạng code khai báo; state ánh xạ tài nguyên thật với cấu hình; plan, apply [@tf-docs] | | Provider azurerm và azapi; state trên Blob |
| GitHub Actions và OIDC | Workflow nhận token ngắn hạn từ Entra qua federated credential, không lưu secret [@gh-oidc-azure] | | Hai workflow: CI và Terraform |
| Grafana, Telegram Bot API | Dashboard và alert rule [@grafana-docs]; bot gửi tin qua HTTPS | Bot gửi tối đa 20 tin mỗi phút vào một nhóm [@telegram-faq] | Grafana chạy local, một alert độ trễ; bot chung cho Function và Grafana |

Thêm hai ghi chú. Event Hubs tính TU theo giờ, ít nhất một giờ, và khi vượt TU thì chỉ chiều vào bị giới hạn [@ms-eh-scale]. Với Stream Analytics, tài liệu chỉ nói tính theo giờ và số SU; việc chỉ tính tiền khi job đang chạy là điều nhóm quan sát được trên hóa đơn (@sec:cost).

# THIẾT KẾ HỆ THỐNG VÀ MÔ HÌNH DỮ LIỆU {#sec:design}

## Kiến trúc tổng thể {#sec:arch}

![Kiến trúc tổng thể của hệ thống](figs/architecture-report.png){#fig:arch width=14}

@fig:arch là kiến trúc tổng thể. Khung xanh là resource group trên Azure (region Japan East). Khung nét đứt là máy thành viên chạy producer. Khung vàng là workspace Power BI. Số trong vòng tròn là thứ tự dữ liệu đi (nét liền); chữ A đến E là các mối điều khiển (nét đứt tím). Màu nét chia ra ba nhánh dữ liệu, bước chuẩn bị dữ liệu (xám) và điều khiển (tím).

Bước chuẩn bị (xám):

- (1) Tải bộ REES46 từ Kaggle một lần và đổi sang Parquet trên máy. Đây không phải luồng dữ liệu từ Kaggle.

Nhánh real-time (xanh dương):

- (2) Producer Python đọc Parquet, làm giàu, chèn kịch bản và gửi event JSON qua giao thức Kafka tới Event Hubs.
- (3) Stream Analytics đọc hub `events` bằng một consumer group riêng.
- (4) Dữ liệu tham chiếu (bảng giá 189,284 sản phẩm, 34 tỉnh) nạp vào Stream Analytics; luật 3 join bảng giá.
- (5) KPI mỗi phút đẩy sang streaming dataset cho dashboard real-time của Power BI.

Nhánh vận hành và cảnh báo (cam):

- (6) KPI, độ trễ và cảnh báo ghi vào Azure SQL bằng managed identity.
- (7) Cảnh báo của bốn luật gửi sang Azure Functions.
- (8) Function gộp cảnh báo thành một tin và gửi Telegram tới nhóm trực.
- (9) Grafana chạy local đọc Azure SQL bằng một app Entra chỉ đọc, hiển thị cho đội vận hành.
- (10) Grafana gửi cảnh báo độ trễ pipeline tới Telegram.

Nhánh lịch sử (xanh lá):

- (11) Stream Analytics ghi event thô dạng Parquet vào data lake theo thư mục ngày giờ.
- (12) Synapse serverless đọc Parquet, dựng view silver và star schema gold.
- (13) Power BI đọc lớp gold cho báo cáo lịch sử. Báo cáo phát hành qua Power BI App cho giám đốc và quản lý sàn, miền, có phân quyền theo dòng.

Hình còn hai mũi tên không đánh số. Một là báo cáo lịch sử đọc thêm bảng `dbo.alerts` trong Azure SQL cho trang cảnh báo. Hai là Synapse đọc file tỉnh trong dữ liệu tham chiếu để dựng `dim_province`.

Phần điều khiển có năm mối. Mọi thứ là mã trong GitHub (A). GitHub Actions chạy kiểm tra và chạy Terraform (B). Terraform dựng tài nguyên trong resource group (C). Entra ID lo đăng nhập: Azure SQL và Synapse chỉ nhận tài khoản Entra (D). GitHub Actions đăng nhập Azure qua Entra bằng OIDC, không cần secret (E).

## Data contract {#sec:contract}

Data contract là thỏa thuận về hình dạng dữ liệu giữa các phần do những người khác nhau viết. Producer sinh đúng định dạng, Stream Analytics đọc và ghi đúng định dạng, dashboard đọc đúng cột. Muốn đổi trường nào thì sửa tài liệu contract trước, rồi mới sửa mã. Các trường chính của một event nằm ở @tbl:contract.

Table: Các trường chính của event đầu vào {#tbl:contract widths=4,3,9}
| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| `event_id` | chuỗi UUID | Định danh duy nhất, dùng để loại trùng |
| `event_type` | chuỗi | `view`, `cart` hoặc `purchase` |
| `event_time` | thời gian UTC | Thời điểm sự kiện xảy ra sau khi phát lại; Stream Analytics xử lý theo trường này |
| `original_time` | thời gian UTC | Thời điểm gốc trong REES46, để truy vết |
| `sent_time` | thời gian UTC | Lúc producer gửi, dùng đo độ trễ |
| `user_id`, `session_id` | số, chuỗi | Từ REES46 hoặc mã giả của kịch bản (từ 900,000,000 trở lên) |
| `order_id` | chuỗi | Chỉ có ở `purchase`, sinh từ phiên |
| `device_id`, `is_new_account` | chuỗi, bool | Giả lập; luật 2 dựa vào hai trường này |
| `product_id`, `category_code`, `brand` | số, chuỗi | Từ REES46; danh mục và thương hiệu có thể `null` |
| `price_vnd` | số nguyên | Giá USD nhân 25,850 |
| `channel`, `province_code` | chuỗi | Sàn và mã tỉnh giả lập |
| `payment_method`, `voucher_code` | chuỗi | Chỉ có ở `purchase`; voucher có thể `null` |
| `is_fraud`, `scenario`, `is_late` | bool, chuỗi, bool | Nhãn đánh giá; luật không được đọc |
| `schema_version` | số nguyên | Phiên bản contract, hiện là 1 |

Một event mua hàng mẫu:

```json
{"schema_version": 1, "event_id": "7f0c2a3e-5b1d-4c7e-9a52-1d2f3e4a5b6c",
 "event_type": "purchase", "event_time": "2026-11-11T13:15:03.120Z",
 "original_time": "2019-11-17T09:15:03Z", "sent_time": "2026-11-11T13:15:03.150Z",
 "user_id": 512386086, "session_id": "0f039697-fedc-40fa-8830-39c1e8a2b9d4",
 "order_id": "o_0f039697fedc", "device_id": "dev_8a41c2d93f07",
 "is_new_account": false, "product_id": 1004856,
 "category_code": "electronics.smartphone", "brand": "samsung",
 "price_vnd": 3319657, "channel": "shopee", "province_code": "HCM",
 "payment_method": "momo", "voucher_code": "FREESHIP",
 "is_fraud": false, "scenario": null, "is_late": false}
```

Các quy ước quan trọng:

- Có ba mốc thời gian. `event_time` là giờ xảy ra; khi chạy live, nó bằng giờ hiện tại để Stream Analytics so được với lúc event đến. `sent_time` là lúc producer gửi. `EventEnqueuedUtcTime` là lúc Event Hubs nhận; Event Hubs tự gắn vào, không nằm trong payload.
- Số đơn là số `order_id` khác nhau; GMV là tổng `price_vnd` của các event `purchase`.
- Luôn gửi đủ trường; trường không áp dụng thì để `null`.
- Partition key là `user_id`, nên event của cùng một người dùng nằm chung một partition và giữ đúng thứ tự.
- Gian lận `payment_outage` không có event nào mang nhãn. Kịch bản này bỏ bớt purchase thật, nên nhãn của nó là một khoảng thời gian ghi trong file ground truth.

Dữ liệu tham chiếu là hai file CSV, nạp vào Stream Analytics và Synapse. `price_list.csv` có giá tham chiếu của 189,284 sản phẩm, lấy trung vị giá dương của từng sản phẩm trong cả tháng. Đây là giá ước tính, không phải giá niêm yết. `provinces.csv` có 34 tỉnh thành, kèm tên, miền (`bac`, `trung`, `nam`) và dân số.

## Luồng ETL tự động {#sec:etl}

Khi pipeline chạy, không có bước nào phải làm tay. Luồng có bốn bước:

1. Extract: producer đọc file Parquet, bỏ dòng trùng ngay lúc đọc, làm giàu từng dòng, chèn kịch bản, rồi phát lại theo nhịp gốc nhân hệ số `--speed`. Event lên Event Hubs bằng giao thức Kafka qua TLS.
2. Transform: một query Stream Analytics đọc input một lần trong `WITH`, rồi chia ra các nhánh tính KPI, bốn luật và độ trễ. Phải đọc một lần vì theo nhóm quan sát, mỗi `FROM` mở một receiver riêng, mà mỗi partition chỉ cho tối đa 5 receiver cùng lúc (loại non-epoch) trong một consumer group [@ms-eh-quotas].
3. Load: cùng một query ghi ra bảy đầu ra (@tbl:outputs).
4. Phục vụ lịch sử: view silver và gold trên Synapse serverless đọc thẳng file Parquet trong lake. Các view được tạo bằng script từ Git.

Table: Bảy đầu ra của query Stream Analytics {#tbl:outputs widths=4,6,6}
| Đầu ra | Đích | Dùng cho |
|---|---|---|
| `raw_archive` | Data lake, Parquet theo `yyyy/MM/dd/HH` | Lớp bronze, báo cáo lịch sử |
| `kpi_1min` | Data lake, JSON | Lưu trữ KPI |
| `kpi_1min_sql` | Azure SQL `dbo.kpi_1min` | Grafana |
| `kpi_1min_powerbi` | Power BI streaming dataset | Dashboard real-time |
| `pipeline_latency` | Azure SQL `dbo.pipeline_latency` | Grafana, cảnh báo độ trễ |
| `alerts_sql` | Azure SQL `dbo.alerts` | Panel cảnh báo, trang 4 Power BI |
| `alerts_function` | Azure Functions qua HTTP | Tin Telegram |

Job có một input Event Hubs, hai input tham chiếu và bảy output. Event thô ghi thẳng vào lake, không chờ cửa sổ, theo lô: ghi khi gom đủ ít nhất 2,000 dòng hoặc khi đã chờ 1 phút. Lưu lượng thử nghiệm thấp nên thường chạm mốc 1 phút trước, vì vậy mỗi phút ra khoảng một file nhỏ (@sec:storage). KPI và cảnh báo phải chờ cửa sổ một phút đóng, rồi chờ thêm event trễ 60 giây, nên ra chậm hơn event thô (xem @sec:latency).

![Producer đang phát event lên Event Hubs](../slides/img/crop/producer-terminal.png){#fig:producer width=7}

@fig:producer là màn hình producer trong một lượt chạy. Mỗi dòng báo số event đã gửi, tốc độ và độ trễ so với lịch phát lại.

## Thiết kế bốn luật {#sec:rules}

Cả bốn luật dùng kỹ thuật có sẵn của Stream Analytics; nhóm không tự viết thuật toán. Ngưỡng của luật 1 và 3 được chọn sau khi đo hành vi thật trong cả tháng (@tbl:rules).

Table: Thiết kế bốn luật {#tbl:rules widths=3,5,4,5}
| Luật | Kỹ thuật | Điều kiện báo | Căn cứ từ dữ liệu thật |
|---|---|---|---|
| 1. Bot | Đếm đơn khác nhau theo người dùng, tumbling 1 phút | > 10 đơn | Người dùng thật tối đa 3 đơn khác nhau mỗi phút |
| 2. Săn voucher | Đếm tài khoản mới theo thiết bị và voucher, hopping 10 phút bước 1 phút | > 3 tài khoản | Mỗi người dùng thật có thiết bị riêng (giả định giả lập) |
| 3. Sai giá | JOIN bảng giá tham chiếu, tumbling 1 phút theo sản phẩm | Giá trung bình thấp hơn tham chiếu quá 50% | Giá một sản phẩm dao động tới 1.67 lần ở p99 |
| 4. Sự cố thanh toán | Số đơn mỗi phút vào `AnomalyDetection_SpikeAndDip`, chế độ `dips` | Mô hình báo bất thường, độ tin cậy 80 | Hai sự cố thật về 0 đơn |

Luật 2 dùng cửa sổ hopping vì ở lượt chạy đầu, cửa sổ tumbling 10 phút đã bỏ lọt một thiết bị: ranh giới cửa sổ cắt 6 tài khoản thành 3 cộng 3, không bên nào vượt ngưỡng. Luật 3 chỉ báo giá thấp, vì bán giá cao hơn tham chiếu thì cửa hàng không lỗ. Luật 4 cần một điểm cho mọi phút có lưu lượng, kể cả phút có lượt xem mà không có đơn (giá trị 0). Nếu bỏ những phút đó, đoạn mất đơn sẽ biến mất khỏi chuỗi đầu vào. Luật 4 cũng chặn cảnh báo 10 phút đầu để mô hình có đủ lịch sử. Đoạn query của luật 1:

```sql
SELECT System.Timestamp() AS alert_time, 'bot' AS rule_name,
       CAST(user_id AS nvarchar(max)) AS entity_id,
       CAST(COUNT(DISTINCT order_id) AS float) AS metric_value
FROM ev
WHERE event_type = 'purchase'
GROUP BY user_id, TUMBLINGWINDOW(minute, 1)
HAVING COUNT(DISTINCT order_id) > 10
```

Cả bốn luật trả về cùng 8 cột (thời điểm, tên luật, loại và mã đối tượng, chỉ số, giá trị, ngưỡng, mã event). Chúng được gộp bằng `UNION` rồi ghi ra Azure SQL và Functions. Kết quả đánh giá nằm ở @sec:eval.

## Mô hình dữ liệu trên data lake {#sec:star}

### Ba lớp bronze, silver, gold

Dữ liệu lịch sử đi qua ba lớp theo kiến trúc medallion [@ms-medallion] (@tbl:layers). Chỉ lớp bronze là file thật. Silver và gold là view trên Synapse serverless, không chép dữ liệu ra. @fig:medallion vẽ đường dữ liệu đi qua ba lớp tới Power BI.

![Ba lớp bronze, silver, gold](figs/medallion.png){#fig:medallion width=15}

Table: Ba lớp dữ liệu trên data lake {#tbl:layers widths=2,5,3,6}
| Lớp | Nằm ở đâu | Dạng | Việc làm ở lớp này |
|---|---|---|---|
| Bronze | Container `lake`, thư mục `raw_archive/yyyy/MM/dd/HH` | File Parquet do Stream Analytics ghi | Giữ nguyên event và thời điểm Event Hubs nhận |
| Silver | `silver.events_raw`, `silver.events` | View | Ép kiểu, lấy năm, tháng, ngày, giờ từ đường dẫn thành cột; bỏ dòng thiếu khóa; loại trùng theo `event_id` |
| Gold | Schema `gold` | View | Star schema: `fact_events` và 5 dimension cho Power BI |

`silver.events_raw` dùng hàm `filepath()` để biến các cấp thư mục thành cột phân vùng. Khi lọc theo các cột này, Synapse chỉ mở file của phân vùng cần đọc. `silver.events` loại trùng bằng `ROW_NUMBER` theo `event_id`, giữ bản Event Hubs nhận sau cùng. Hàm này cần thấy mọi dòng, nên truy vấn trên `silver.events` không tỉa được phân vùng nữa. Các view gold đọc `silver.events` trên toàn bộ lịch sử, nên cũng không tỉa phân vùng. Chỉ các truy vấn đo theo từng lượt chạy mới lọc phân vùng trên `silver.events_raw` trước, rồi mới loại trùng.

### Từ bảng phẳng sang star schema {#sec:flat-star}

Mục này trình bày bảy bước nhóm đi từ event phẳng tới star schema.

Bước 1, điểm xuất phát. Mỗi event trong silver là một dòng phẳng có sẵn mọi thông tin. Ba dòng mẫu dưới đây (bớt cột) cho thấy hai vấn đề. Thông tin của sản phẩm `1004856` lặp lại ở mọi dòng của sản phẩm đó. Event chỉ có mã tỉnh `HCM`, không có tên tỉnh, miền hay dân số, mà báo cáo và phân quyền lại cần miền.

Table: Ba event phẳng của cùng một sản phẩm {#tbl:flat widths=3,9,3,3,2,3}
| Loại | Danh mục | Thương hiệu | Sàn | Mã tỉnh | Thanh toán |
|---|---|---|---|---|---|
| view | electronics.smartphone | samsung | shopee | HCM | `null` |
| cart | electronics.smartphone | samsung | shopee | HCM | `null` |
| purchase | electronics.smartphone | samsung | shopee | HCM | momo |

Bước 2, chọn grain. Grain là định nghĩa một dòng của bảng fact [@kimball-dwt]. Nhóm chọn: một dòng fact là một event sau khi loại trùng. Nhóm không gộp sẵn theo đơn, vì báo cáo cần cả phễu view, cart, purchase và tỷ lệ chuyển đổi theo phiên. Gộp theo đơn thì mất các event xem và thêm giỏ.

Bước 3, chọn dimension từ câu hỏi của báo cáo. Mỗi dimension trả lời một câu hỏi mà bốn trang báo cáo cần: khi nào (ngày, giờ), sản phẩm gì (danh mục, thương hiệu), bán trên sàn nào, ở tỉnh và miền nào, trả bằng gì. Báo cáo không hỏi thì không tạo dimension; ví dụ không có dimension thiết bị hay voucher.

Bước 4, tách từng dimension. Cách tạo từng view nằm ở @tbl:dims, lấy theo mã SQL của lớp gold.

Table: Cách tạo năm dimension {#tbl:dims widths=3,3,3,7}
| Dimension | Tạo từ | Khóa | Cách làm |
|---|---|---|---|
| `dim_date` | `event_time` của silver | `date_key` = `yyyyMMddHH` (số nguyên) | `DISTINCT` theo giờ, thêm ngày, năm, quý, tháng, thứ, giờ UTC |
| `dim_product` | silver | `product_id` | Mỗi sản phẩm lấy dòng Event Hubs nhận sau cùng (`ROW_NUMBER`); tách `category_code` theo dấu chấm thành 3 cấp danh mục |
| `dim_channel` | silver | tên sàn | `DISTINCT` |
| `dim_province` | file `provinces.csv` | mã tỉnh | Đọc thẳng file tham chiếu bằng `OPENROWSET`, thêm tên tỉnh, miền, dân số |
| `dim_payment` | silver, chỉ `purchase` | phương thức | `DISTINCT`, thiếu thì gán `(unknown)` |

Mỗi dimension có một lựa chọn riêng:

- `dim_date` có grain theo giờ, không theo ngày, vì đợt sale thay đổi theo từng giờ. Hạn chế: view chỉ có những giờ có event, không phải lịch đầy đủ.
- `dim_product` gộp cả ba cấp danh mục vào một bảng, không tách bảng danh mục riêng. Đây là chọn star thay vì snowflake: ít phép nối, đúng mô hình Power BI khuyến nghị [@ms-pbi-star]. Mỗi sản phẩm giữ giá trị mới nhất, ghi đè giá trị cũ, giống slowly changing dimension type 1.
- `dim_province` là dimension duy nhất có thêm thông tin mà event không có: miền (dùng để phân quyền) và dân số.
- `dim_payment` chỉ dùng cho đơn mua; event xem và thêm giỏ có khóa thanh toán `NULL`.

![Tách một event phẳng thành fact và năm dimension](figs/flat-to-star.png){#fig:flat-star width=15}

@fig:flat-star cho thấy từng nhóm trường của một event mua hàng đi về dimension nào. Thứ tự trường trong JSON được xếp lại theo dimension cho dễ nhìn; giá trị vẫn là ví dụ ở @sec:contract. Mỗi màu là một dimension. Chữ xám là các trường không đưa vào gold (`schema_version`, thiết bị, `is_new_account`, voucher, các mốc thời gian phụ). Các trường còn lại đi thẳng vào `fact_events`.

Bước 5, chọn cột cho bảng fact. `fact_events` giữ khóa tới năm dimension, số đo `price_vnd`, các cờ `is_fraud`, `is_late`, `scenario`, và các cột ở mức event như `event_type`, `user_id`, `session_id`, `order_id`. Khóa ngày được tính lại từ `event_time` bằng đúng công thức của `dim_date`. Các cột mô tả như danh mục, thương hiệu, tên tỉnh đã sang dimension, không còn lặp trong fact. Hai chỉ số chính tính trên fact: số đơn là `COUNT(DISTINCT order_id)` của purchase, GMV là tổng `price_vnd` của purchase.

Bước 6, các lựa chọn thiết kế và lý do:

- Dùng khóa tự nhiên (mã sản phẩm, tên sàn, mã tỉnh), không dùng khóa thay thế. Synapse serverless chỉ có view, không có chỗ lưu bảng ánh xạ khóa thay thế; còn khóa tự nhiên trong dữ liệu đã ổn định.
- Mọi lớp là view, không có bảng vật lý. Không tốn thêm chỗ lưu và luôn khớp với lake. Đổi lại, lần đọc nào cũng phải quét file Parquet và trả tiền theo dữ liệu quét (@sec:storage).
- Không có `fact_alerts`. Cảnh báo nằm ở Azure SQL, Synapse không đọc được qua nguồn dữ liệu của lake. Power BI đọc thẳng bảng `dbo.alerts`.
- Kiểm tra sau khi dựng (21/11/2026): `fact_events` và `silver.events` cùng 193,807 dòng, `dim_province` đủ 34 dòng, không có sản phẩm nào trong fact thiếu dòng ở `dim_product`.

Bước 7, Power BI dùng mô hình. Mỗi dimension nối với fact theo quan hệ một nhiều, lọc một chiều từ dimension xuống fact. Phân quyền theo dòng đặt bộ lọc trên `dim_channel` và `dim_province`. Bộ lọc tự lan xuống `fact_events`, nên trang nào dùng fact cũng bị giới hạn theo sàn hoặc miền (@sec:rls). @fig:star-erd là sơ đồ star schema cuối cùng: fact ở giữa, năm dimension xung quanh. Quan hệ với `dim_date`, `dim_product`, `dim_channel` và `dim_province` là bắt buộc; chỉ quan hệ với `dim_payment` là tùy chọn vì `payment_key` bằng `NULL` ở event xem và thêm giỏ. Để hình gọn, hình không vẽ bốn cột phân vùng của fact và chỉ vẽ cột chính của `dim_date`; view này còn các cột năm, quý, tháng, ngày trong tháng và thứ trong tuần.

![Star schema của lớp gold](figs/star-erd.png){#fig:star-erd width=15}

## Luồng cảnh báo {#sec:alert-flow}

Cảnh báo đi theo hai đường riêng. Cảnh báo của bốn luật đi từ Stream Analytics sang Azure Functions, rồi tới Telegram. Grafana chỉ gửi một loại cảnh báo: độ trễ pipeline vượt 5,000 ms suốt 1 phút. Grafana vẫn hiện panel từ `dbo.alerts`, nhưng không gửi Telegram cho bốn luật, để khỏi trùng tin.

Function `fraud_alert` được viết theo cách Stream Analytics gửi dữ liệu. Stream Analytics gửi từng lô qua HTTP, chờ mã 200, quá thời gian thì gửi lại; đôi khi nó gửi lô rỗng để thử kết nối. Vì vậy Function:

- gộp cả lô thành một tin Telegram, vì bot chỉ được gửi tối đa 20 tin mỗi phút vào một nhóm [@telegram-faq];
- chặn tin lặp trong 10 phút theo luật và đối tượng, vì luật 2 dùng cửa sổ hopping nên một thiết bị ra khoảng 10 dòng cảnh báo;
- luôn trả 200 thật nhanh và nhận cả lô rỗng.

Mỗi tin có số cảnh báo, giờ, tên luật, đối tượng, giá trị đo và ngưỡng (@fig:telegram ở @sec:eval). Riêng luật 4, ngưỡng 90 trong tin chỉ để hiển thị; điều kiện báo thật là `IsAnomaly = 1` do mô hình trả về.

## Bảo mật và phân quyền {#sec:security}

Nhóm theo bốn nguyên tắc: quyền tối thiểu, không dùng mật khẩu SQL, dùng danh tính được quản lý thay cho secret, và secret chỉ nằm trong file `.env` (không lên Git) hoặc trong app settings. Ai có quyền gì nằm ở @tbl:iam.

Table: Phân quyền theo người và dịch vụ {#tbl:iam widths=4,5,7}
| Ai | Ở đâu | Quyền |
|---|---|---|
| Nhóm trưởng | Subscription, SQL, Synapse | Owner; quản trị Entra của SQL server; Synapse Administrator |
| Ba thành viên | Resource group | Contributor, Storage Blob Data Reader (một người thêm quyền ghi container `lake` để thử CETAS) |
| Ba thành viên | Azure SQL, Synapse | `db_owner`; Synapse SQL Administrator |
| App CI (GitHub Actions) | Resource group, state Terraform | Contributor; ghi Blob của state; không tạo được role |
| Producer | Event Hubs | Policy `producer-send` chỉ gửi |
| Stream Analytics | Event Hubs, Azure SQL | Policy `asa-listen` chỉ nghe; managed identity chỉ `SELECT`, `INSERT` trên ba bảng output |
| Grafana | Azure SQL | App Entra riêng, chỉ `db_datareader` |

![Role assignment trên resource group](../slides/img/crop/iam-rg.png){#fig:iam-rg width=12}

@fig:iam-rg là danh sách role assignment trên resource group chung. Azure SQL và Synapse chỉ cho đăng nhập bằng Entra ID. Stream Analytics ghi vào SQL bằng managed identity, nên cấu hình job không chứa mật khẩu nào. Có hai ngoại lệ có chủ ý. Grafana chạy trên máy cá nhân, không dùng được managed identity, nên phải dùng app Entra có client secret hạn tới 31/12/2026. Firewall của SQL và Synapse mở mọi IP vì IP nhà thành viên hay đổi; bù lại chỉ nhận đăng nhập Entra. Vẫn còn vài chỗ dùng khóa: producer và Stream Analytics vào Event Hubs bằng SAS policy, Stream Analytics ghi Storage bằng account key.

## Hạ tầng dạng code và CI/CD {#sec:iac}

Phần lớn tài nguyên trong resource group được viết bằng Terraform. Ngoại lệ gồm: resource group và các role Azure cấp tay, hai namespace tạm để đo độ trễ theo region, một app setting của Function đặt tay, và mã Function deploy bằng file zip ngoài CI. State Terraform nằm trên một Blob riêng, có versioning và khóa chống xóa. Query Stream Analytics, view SQL, dashboard Grafana và báo cáo Power BI (định dạng PBIP) cũng nằm trong Git. Thay đổi mã và hạ tầng đi qua pull request có check bắt buộc.

Quy trình CI/CD:

1. Mọi pull request phải qua hai check bắt buộc: `lint-test` (ruff, pytest) và `tf-validate` (định dạng và kiểm tra Terraform).
2. Pull request sửa hạ tầng hoặc query còn chạy `terraform plan`, và báo đỏ nếu plan sẽ hủy hoặc tạo lại tài nguyên. Check này bắt được lúc Azure tự điền thuộc tính làm Terraform muốn tạo lại tài nguyên.
3. Sau khi merge, thành viên chạy tay workflow với một trong bốn lệnh: `plan`, `apply`, `destroy-eventhubs`, `destroy`.
4. GitHub Actions đăng nhập Azure bằng OIDC: workflow nhận token ngắn hạn từ Entra ID qua federated credential, app CI không có client secret [@gh-oidc-azure].

Có lệnh `destroy-eventhubs` vì Event Hubs tính tiền theo giờ tồn tại [@ms-retail-prices]. Buổi test nào cũng kết thúc bằng việc hủy riêng Event Hubs; các tài nguyên không tốn tiền khi rảnh thì giữ lại (@sec:cost).

# HIỆN THỰC VÀ KẾT QUẢ {#sec:results}

## Dựng và vận hành môi trường {#sec:ops}

Event Hubs tính tiền theo giờ tồn tại [@ms-eh-scale], còn Stream Analytics chỉ tốn tiền trong giờ chạy (theo hóa đơn nhóm quan sát). Vì vậy nhóm không để hệ thống chạy suốt. Buổi test nào cũng theo đúng thứ tự:

1. Chạy workflow `apply` trên GitHub Actions để dựng lại Event Hubs và cập nhật query.
2. Mỗi thành viên chạy script lấy khóa gửi mới vào file `.env`, vì mỗi lần dựng lại Event Hubs thì khóa đổi.
3. Kiểm tra quyền ghi SQL của Stream Analytics, rồi start job.
4. Chạy producer với kịch bản cần test.
5. Stop job Stream Analytics trước, rồi chạy workflow `destroy-eventhubs`.
6. Kiểm tra ba điều: không còn namespace Event Hubs, job ở trạng thái Stopped, service Grafana đã dừng.

Các cấu hình chính và lý do chọn nằm ở @tbl:config.

Table: Cấu hình chính của môi trường cloud {#tbl:config widths=5,4,7}
| Mục cấu hình | Giá trị | Lý do |
|---|---|---|
| Region | japaneast | Nằm trong 5 region tài khoản sinh viên được phép; độ trễ đo được tương đương các region khác (@sec:latency) |
| Event Hubs | Standard, 1 TU, 4 partition | Gói thấp nhất có giao thức Kafka [@ms-eh-kafka]; 1 TU đủ cho tốc độ phát lại tối đa khoảng 970 event/s |
| Stream Analytics | StandardV2, 1/3 SU | Mức nhỏ nhất API cho phép; đủ cho lưu lượng test |
| Late-arrival / out-of-order tolerance | 60 s / 60 s, policy Adjust | Lớn hơn độ trễ cố ý 50 s của producer, để event trễ vẫn vào đúng phút |
| Azure SQL | Free offer, serverless, tự pause | Không tốn tiền trong hạn mức 100,000 vCore-giây mỗi tháng |
| Functions | Linux Consumption, Python 3.12 | Không tốn tiền khi không có cảnh báo |
| Synapse | Chỉ serverless SQL pool | Tính theo dữ liệu quét; không tạo dedicated pool |

Một số lỗi đã gặp và cách sửa:

- `terraform plan` xanh nhưng `apply` lỗi. API Azure chỉ kiểm giá trị lúc tạo: số streaming unit của StandardV2 phải nhập theo đơn vị nhân 10 (tối thiểu 3), và output Parquet bắt buộc có hai tham số gom lô. Từ đó, thay đổi hạ tầng nào cũng được nhóm trưởng chạy thử trọn quy trình trên máy trước khi giao thành viên.
- Một output lỗi làm kẹt mọi output. Với chính sách lỗi mặc định, khi một output ghi hỏng (ví dụ SQL chưa có user cho identity của job), cả job ngừng ghi và thử lại khoảng 30 giây một lần. Event không mất, nhưng số đo độ trễ của đợt đó không dùng được. Vì vậy bước kiểm tra quyền SQL được đặt trước bước start job.
- Hàm `MIN`, `MAX` trên chuỗi qua được bước biên dịch query nhưng lỗi khi job chạy. Vì vậy cột `event_id` của cảnh báo luôn để `NULL`.
- Function mất mã sau khi đổi khóa storage. Terraform chỉ cập nhật một trong hai app setting chứa chuỗi kết nối; setting còn lại phải đặt tay rồi khởi động lại app.

## Tốc độ đọc và ghi {#sec:throughput}

Nhóm đo tốc độ ghi tới hai đích, mỗi phép đo lặp 3 lần (@tbl:throughput). Với Kafka chạy local, producer gửi 200,000 event ở mức đặt rất cao, mỗi lần khoảng 5.3 giây, để biết producer nhanh nhất được bao nhiêu. Với Event Hubs 1 TU, mỗi mức tốc độ chạy khoảng 60 giây để biết cloud chịu được bao nhiêu. Tốc độ là số event đích đã xác nhận chia cho thời gian chạy.

Table: Tốc độ ghi và đọc đo được {#tbl:throughput widths=4,6,6}
| Chiều | Kafka local | Event Hubs Standard 1 TU |
|---|---|---|
| Ghi | khoảng 37,500 event/s (mức trần của producer một luồng) | nhận kịp hoàn toàn 1,000 event/s; ổn định khoảng 1,500 event/s; vượt ngắn hạn 2,266 event/s trong khoảng 1 phút |
| Đọc | khoảng 700,000 event/s (khoảng 430 MB/s); 1.0 đến 2.1 triệu event/s khi dữ liệu còn trong cache | chưa đo |

Có ba nhận xét:

- Producer không phải nút thắt: trên máy đo, nó gửi nhanh gấp khoảng 25 lần mức Event Hubs nhận.
- Tốc độ dừng ở khoảng 1,500 event/s. Con số này khớp với giới hạn 1 MB/s của 1 TU hơn là giới hạn 1,000 event/s [@ms-eh-scale]: event của nhóm khoảng 637 byte, nên 1 MB/s là khoảng 1,570 event/s. Đây là suy luận từ số đo. Gửi theo lô lớn hơn cũng không nâng được mức ổn định.
- Metric `ThrottledRequests` luôn bằng 0 dù đã chạm trần. Với client Kafka, dấu hiệu bị giới hạn là tốc độ không tăng và producer trễ lịch ngày càng nhiều.

Đọc nhanh hơn ghi hàng chục lần, vì consumer lấy message theo lô lớn và không chờ broker xác nhận. Phía cloud, phép đo gần nhất là truy vấn trên Synapse serverless: quét 330 MB trong 86.6 giây (@sec:laptop-cloud). Đây là thời gian của một truy vấn, không phải tốc độ đọc thuần. Tốc độ đọc từ Event Hubs chưa đo được trong đồ án; theo tài liệu, 1 TU cho đọc ra tối đa 2 MB/s hoặc 4,096 event/s [@ms-eh-scale].

Từ các số này, nhóm giữ hệ số phát lại `--speed` tối đa là 4: đỉnh gốc 243 event/s nhân 4 là khoảng 970 event/s, vẫn dưới mức Event Hubs nhận kịp hết.

## Độ trễ {#sec:latency}

### Độ trễ trong pipeline

Nhóm đo độ trễ từng chặng riêng, vì đồng hồ máy producer và đồng hồ Azure lệch nhau:

- Producer tới Event Hubs: đo từ lúc gửi tới lúc nhận xác nhận (ack), cùng một đồng hồ trên máy producer. Trung bình khoảng 118 đến 122 ms tới japaneast.
- Event Hubs tới Stream Analytics: hiệu của hai mốc đều do Azure gắn (`EventEnqueuedUtcTime` và `EventProcessedUtcTime`), lấy trung bình theo phút. Buổi chạy 22/11 có trung vị các phút là 136 ms ở lượt A2 (23 phút, 113,928 event) và 128 ms ở lượt B (31 phút, 498,298 event).

Cộng hai chặng, từ lúc gửi tới lúc Stream Analytics xử lý mất **khoảng 250 đến 260 ms** (ước tính). Đây là cộng hai phép đo ở hai thời điểm khác nhau, không phải đo thẳng. Nhóm không dùng cột độ trễ producer tới Event Hubs tính trong query. Cột này so `sent_time` của máy producer với giờ Azure, nên ra số âm (trung bình từ −61 đến −91 ms) do lệch đồng hồ.

Có hai điểm lạ chưa giải thích được. Ở lượt A2, phút ngay sau khi start job có độ trễ 6,775 ms, các phút khác 125 đến 197 ms; có thể do job vừa khởi động. Metric `InputEvents` của job lớn hơn số event đã gửi (1,135,421 so với 726,154, trong đó có 8,000 event rác từ lần đo region đầu tiên). Phần chênh còn lại chưa rõ vì sao.

Độ trễ xử lý khác với độ trễ người dùng thấy. KPI chỉ được ghi khi cửa sổ một phút đóng, mà cửa sổ còn phải chờ thêm 60 giây cho event trễ. Vì vậy số liệu hiện trên dashboard sau 1 đến 3 phút. Nhóm chấp nhận chậm như vậy để KPI tính đúng theo giờ xảy ra. Trong lượt kiểm tra 17/11 có 5% event trễ 50 giây (76,790 event, 3,803 event trễ). KPI trong SQL khớp với dữ liệu thô ở cả 16 trên 16 phút, tổng GMV hai bên cùng là 13,943,590,057 VND, và metric `DroppedOrAdjustedEvents` bằng 0.

![Metric của job Stream Analytics trên portal](figs/asa-metrics.png){#fig:asa-metrics width=12}

@fig:asa-metrics là metric của job trên portal trong một buổi chạy: số event vào và ra mỗi phút.

### Độ trễ theo region

Rubric yêu cầu đo độ trễ khi đặt dịch vụ ở các region khác nhau. Nhóm dựng thêm hai namespace Event Hubs tạm ở koreacentral và centralindia. Từ cùng một máy ở Việt Nam, nhóm gửi 2,000 event 600 byte ở 50 event/s và đo thời gian tới khi nhận ack. Mỗi region đo hai lần; đo xong thì xóa ngay hai namespace tạm (@tbl:region).

Table: Độ trễ ack từ Việt Nam tới Event Hubs theo region (ms) {#tbl:region widths=4,2,2,2,2,2}
| Region | Lần | Trung bình | p50 | p95 | p99 |
|---|---:|---:|---:|---:|---:|
| japaneast | 1 | 117.9 | 94 | 141 | 844 |
| japaneast | 2 | 121.6 | 94 | 172 | 922 |
| koreacentral | 1 | 106.8 | 79 | 110 | 937 |
| koreacentral | 2 | 98.0 | 78 | 109 | 703 |
| centralindia | 1 | 126.4 | 94 | 188 | 1,062 |
| centralindia | 2 | 114.5 | 94 | 141 | 922 |

koreacentral thấp nhất ở cả hai lần. Nhưng chênh chỉ vài chục ms và mỗi region mới đo hai lần, nên chưa kết luận chắc được. p99 khoảng 0.7 đến 1.1 giây ở mọi region, nhiều khả năng do lúc mở kết nối và các event đầu (phép đo chưa bỏ phần làm nóng). Phép đo có giới hạn: chỉ đo chặng producer tới Event Hubs; chặng qua Stream Analytics chỉ có ở japaneast vì job đặt ở đó. Cả 6 lần đo không có lỗi gửi.

## Tối ưu lưu trữ và tốc độ đọc {#sec:storage}

### So sánh định dạng

Từ cùng một file Parquet nguồn, nhóm tạo CSV nén gzip, JSON Lines nén gzip và Parquet Zstandard, rồi kiểm cả bốn cho cùng kết quả. Sau đó chạy cùng một truy vấn bằng DuckDB (4 luồng, Intel Core i3-1220P, trung vị 3 lần sau một lần làm nóng). Truy vấn đếm dòng, đếm phiên khác nhau, đếm purchase và cộng giá purchase (@tbl:formats).

Table: Dung lượng và thời gian đọc theo định dạng {#tbl:formats widths=6,3,3}
| Định dạng | Dung lượng | Thời gian |
|---|---:|---:|
| CSV gzip | 2.86 GB | 60.49 s |
| JSON Lines gzip | 3.30 GB | 58.57 s |
| Parquet Zstandard (chuyển đổi lại) | 1.19 GB | 31.63 s |
| Parquet nguồn | 1.19 GB | 11.83 s |

Parquet **nhỏ hơn CSV nén khoảng 58% và đọc nhanh hơn từ 1.9 lần (bản chuyển đổi lại) tới khoảng 5 lần (bản nguồn)**. Lý do nằm ở @fig:parquet: định dạng cột chỉ đọc đúng cột cần, dữ liệu cùng kiểu nằm cạnh nhau nên nén tốt, và thống kê trong file cho phép bỏ qua phần không cần đọc (@sec:theory-storage). Hai file Parquet gần bằng dung lượng nhưng thời gian chênh gần 3 lần. Nhóm chưa đo vì sao; có thể do cách chia row group và cache hệ điều hành. Vì vậy nhóm không cho rằng mọi chênh lệch đều do định dạng.

### Phân vùng và lọc trước khi loại trùng

Stream Analytics ghi event thô vào thư mục theo năm, tháng, ngày, giờ. Lake có 169,736 bản ghi; đếm toàn bộ thì quét 47 MB. Lọc đúng phân vùng giờ 09:00 ngày 15/11/2026 qua `silver.events_raw` thì ra 108,735 dòng và chỉ quét 16 MB. Ở phép so laptop với cloud (@sec:laptop-cloud), Synapse quét 330 MB thay vì cả file 1.19 GB, nhờ chỉ đọc 4 cột. Synapse serverless tính tiền theo dữ liệu quét, nên hai cách này quyết định chi phí.

`silver.events` loại trùng bằng hàm cửa sổ, nên truy vấn trên view này không tỉa được phân vùng. Các view gold dựng trên `silver.events`, nên lần đọc nào cũng quét toàn bộ lịch sử. Đây là hạn chế đã biết khi chỉ dùng view. Các truy vấn đo theo từng lượt chạy (như phép đếm trên) lọc phân vùng trên `silver.events_raw` trước, rồi mới loại trùng.

### Gộp file nhỏ bằng CETAS

Stream Analytics ghi ra nhiều file nhỏ: phân vùng giờ nói trên có 57 file, trung bình khoảng 0.52 MiB mỗi file. File nào cũng tốn một lần mở và đọc metadata, nên nhiều file nhỏ làm truy vấn chậm và tốn lượt đọc. Nhóm thử dùng CETAS của Synapse serverless [@ms-cetas] ghi lại phân vùng đó sang một thư mục tạm (@tbl:cetas).

Table: Gộp một phân vùng giờ bằng CETAS {#tbl:cetas widths=6,4,4}
| Đo lường | Nguồn | Sau CETAS |
|---|---:|---:|
| Số file Parquet | 57 | 16 |
| Tổng dung lượng | 29.44 MiB | 10.54 MiB |
| Số dòng, số `event_id` khác nhau | 108,735 | 108,735 |
| GMV purchase (VND) | 19,812,462,885 | 19,812,462,885 |
| Dữ liệu quét khi đếm dòng | 4 MB | 2 MB |

Dòng quét dữ liệu là truy vấn chỉ đếm dòng, chạy riêng trong phép thử này, nên không so trực tiếp với con số 16 MB ở trên (truy vấn khác, đo lần khác). CETAS giảm 71.9% số file và 64.2% dung lượng, dữ liệu khớp hoàn toàn. CETAS vẫn ra 16 file vì ghi song song. Đây mới là thử trên một phân vùng, chưa đưa vào lịch chạy, và không chắc phân vùng nào cũng giảm được như vậy.

## Đánh giá bốn luật {#sec:eval}

### Cách đánh giá

Buổi chạy tổng ngày 22/11/2026 có ba lượt, cùng `--speed 4` (@tbl:runs). Giữa lượt A và A2, nhóm sửa query cho đúng định nghĩa của luật, không chỉnh ngưỡng theo dữ liệu test: luật 2 đổi tumbling sang hopping, luật 3 chỉ báo giá thấp, luật 4 chỉ báo giảm (`dips`). Precision và recall tính bằng cách so cảnh báo trong `dbo.alerts` với file ground truth của producer, theo đơn vị riêng của từng luật (@sec:theory-eval).

Table: Ba lượt chạy ngày 22/11/2026 {#tbl:runs widths=2,6,5,3}
| Lượt | Dữ liệu | Kịch bản | Query |
|---|---|---|---|
| A | 01/11/2019 09:00–10:30, 113,928 event, 5% trễ | cả 4 | bản cũ |
| A2 | như A | cả 4 | bản sửa |
| B | 14/11/2019 17:20–19:20, 498,298 event | săn voucher, sai giá, cộng sự cố thật | bản sửa |

### Kết quả

Table: Precision / recall của bốn luật {#tbl:pr widths=5,4,4,4}
| Luật (đơn vị chấm) | A | A2 | B |
|---|---|---|---|
| 1. Bot (người dùng) | 100% / 100% (3/3) | 100% / 100% (3/3) | không có kịch bản |
| 2. Săn voucher (thiết bị) | 100% / 50% (1/2) | 100% / 100% (2/2) | 100% / 100% (2/2) |
| 3. Sai giá (sản phẩm) | 60% / 100% | 100% / 100% (3/3) | 100% / 100% (3/3) |
| 4. Sự cố (khoảng thời gian) | 40% / 100% | không cảnh báo, recall 0% | 100% / 100% (1 cảnh báo) |

Table: Thời gian từ lúc gian lận đủ điều kiện tới cảnh báo đầu tiên {#tbl:detect widths=5,5,3,3}
| Luật | Bắt đầu | Cảnh báo | Sau |
|---|---|---|---|
| 1. Bot (A2) | đơn đầu tiên 10:01:14 | 10:02:00 | 46 s |
| 2. Săn voucher (A2, hopping) | tài khoản thứ 4 lúc 10:04:29 | 10:05:00 | 31 s |
| 2. Săn voucher (A, tumbling) | tài khoản thứ 4 lúc 09:32:49 | 09:40:00 | khoảng 7 phút |
| 3. Sai giá (A2) | đơn giá thấp đầu tiên 10:05:14 | 10:06:00 | 46 s |
| 4. Sự cố thật (B) | purchase về 0 lúc 10:39:19 | 10:41:00 | 1 phút 41 s |

Thời gian cảnh báo trong @tbl:detect là lúc cửa sổ đóng trên trục `event_time`, chưa cộng độ trễ pipeline khoảng 250 ms. Với query đã sửa, **ba luật đầu bắt đủ, không báo nhầm, và báo trong vòng một phút**. Luật 4 bắt được sự cố thật nhưng bỏ sót sự cố giả lập.

![Tin cảnh báo Telegram trong buổi demo 24/11/2026](../slides/img/crop/telegram.png){#fig:telegram width=9}

@fig:telegram là các tin Telegram thật trong buổi demo 24/11/2026. Function gộp ba cảnh báo bot cùng lô thành một tin; mỗi dòng ghi luật, đối tượng, giá trị và ngưỡng.

### Phân tích báo nhầm và bỏ sót

Luật 1 không báo nhầm, và điều này có cơ sở: trong cả tháng, một người dùng thật có tối đa 3 đơn khác nhau trong một phút, còn ngưỡng là trên 10. Nhưng giá trị đo của bot là 19 (A) và 16 (A2), không phải 20, vì 20 đơn trải trong 60 giây rơi vào hai cửa sổ tumbling. Nếu bot bắt đầu đúng giữa phút, 20 đơn bị cắt thành 10 cộng 10 và lọt hẳn. Đây cũng là lỗi đã làm luật 2 bỏ sót ở lượt A. Có hai cách sửa: dùng cửa sổ hopping 60 giây bước 10 giây, hoặc hạ ngưỡng xuống trên 5, vẫn còn xa mức 3 đơn của người thật.

Luật 2 ở lượt A bỏ sót một thiết bị: 6 tài khoản tạo từ 09:29:04 đến 09:31:09 bị ranh giới 09:30 cắt thành 3 cộng 3. Sau khi đổi sang hopping, luật bắt đủ và báo ngay khi có tài khoản thứ 4. Đổi lại, mỗi thiết bị ra khoảng 10 dòng cảnh báo; Function chặn lặp nên mỗi thiết bị chỉ có một tin. Precision 100% của luật này phần lớn nhờ giả định khi mô phỏng: producer gán mỗi người dùng thật một thiết bị riêng, nên dữ liệu chưa thử trường hợp nhiều người dùng chung một thiết bị.

Luật 3 ở lượt A báo nhầm hai sản phẩm thật có giá cao hơn tham chiếu (khoảng 1.98 và 1.50 lần), vì luật cũ lấy độ lệch tuyệt đối. Chỉ báo giá thấp thì hết cả hai. Ước tính trên cả tháng, luật mới vẫn gắn cờ 231 đơn thật (66 sản phẩm), tức 0.025% trong 916,930 đơn, trung vị 4 đơn mỗi ngày; luật cũ hai chiều sẽ gắn cờ 1,140 đơn. Đây là các đơn giảm giá sâu thật, hoặc sản phẩm có giá lên xuống nhiều.

Luật 4 là kết quả yếu nhất:

- Lượt A bắt cả tăng lẫn giảm. Năm cảnh báo đều nằm sau sự cố giả lập: bốn cái là đỉnh lúc số đơn hồi lại, một cái là phút cuối của lượt chạy, chỉ có một phần dữ liệu. Precision 40% có được chỉ vì công cụ chấm cho lệch 2 phút; thực chất lượt A không bắt được sự cố.
- Lượt A2 chỉ bắt giảm, ở độ tin cậy 80, và không ra cảnh báo nào. Sự cố giả lập chỉ làm số đơn giảm khoảng 40% (từ khoảng 100 đến 120 xuống khoảng 65 đơn mỗi phút); mô hình không coi đó là bất thường.
- Lượt B có sự cố thật, đơn về 0. Luật báo đúng một lần, 1 phút 41 giây sau khi purchase biến mất, không báo nhầm. Nhưng suốt khoảng 18 phút sự cố chỉ có một cảnh báo. Có thể với lịch sử 10 điểm, mô hình dần coi 0 là bình thường (chưa kiểm chứng).

Tóm lại, hàm phát hiện bất thường bắt được khi đơn rơi đột ngột về 0, nhưng bỏ qua khi đơn chỉ giảm một phần, và không báo lại khi sự cố kéo dài. Nhóm đề xuất: thử độ tin cậy 70 trên cùng dữ liệu, thêm một luật đơn giản so số đơn với trung bình trượt, hoặc đếm đơn theo từng cách thanh toán. Các đề xuất này chưa được chạy kiểm chứng.

Phép đánh giá có giới hạn chung. Gian lận do nhóm tự tạo, đúng bốn kiểu đã định nghĩa, và khá mạnh (bot 20 đơn mỗi phút, trong khi người thật tối đa 3 đơn). Kết quả 100% chỉ cho thấy luật bắt được đúng các kiểu này, chưa chứng minh được với gian lận thật, vốn cố né ngưỡng. Mỗi cấu hình mới chạy một lần.

## Trực quan hóa {#sec:viz}

Nhóm dùng hai công cụ cho hai nhóm người: Grafana cho đội vận hành, Power BI cho kinh doanh và quản lý. Grafana đọc Azure SQL, làm mới vài giây một lần và có cảnh báo độ trễ. Power BI có báo cáo nhiều trang, phân quyền theo dòng và chia sẻ qua App. Cả hai đều có số mới theo từng phút, vì Stream Analytics tính theo cửa sổ một phút.

### Grafana cho vận hành

![Dashboard Grafana cho đội vận hành](../slides/img/crop/grafana.png){#fig:grafana width=12}

@fig:grafana là dashboard war room trong một lượt chạy, xem 30 phút gần nhất. Mỗi panel trả lời một câu hỏi của người trực:

- Đơn mỗi phút: có đang bán bình thường không. Trong hình, số đơn quanh 100 mỗi phút, có một đỉnh khoảng 400, rồi giảm gần 0 ở mấy phút cuối của lượt.
- Phễu view, cart, purchase: nếu đơn giảm mà lượt xem vẫn đều, lỗi nằm ở khâu mua, không phải do vắng khách.
- GMV theo sàn và top 10 tỉnh: tiền đang đến từ đâu.
- Độ trễ pipeline: số liệu còn tin được không. Độ trễ vượt 5,000 ms suốt 1 phút thì Grafana gửi cảnh báo Telegram.

Thẻ độ trễ gửi tới Stream Analytics (705 ms trong hình) tính từ `sent_time` của máy producer. Vì vậy nó lẫn cả lệch đồng hồ giữa máy gửi và Azure, như đã nói ở @sec:latency; nhóm không lấy thẻ này làm số độ trễ. Dashboard và alert rule được nạp từ file trong Git; sửa gì trên giao diện thì xuất lại vào file trong Git.

### Dashboard real-time trên Power BI {#sec:pbi-realtime}

Stream Analytics ghi KPI mỗi phút theo sàn và tỉnh vào một streaming dataset của Power BI, khoảng 100 dòng mỗi phút. Tile streaming gốc chỉ hiện dòng mới nhất, không cộng dồn được. Vì vậy nhóm dựng một báo cáo có phép tổng trên dataset này, rồi ghim các biểu đồ lên dashboard. Dashboard có bốn tile: tổng số đơn, tổng GMV, số đơn theo phút và GMV theo sàn. Nó cho biết đợt sale đang chạy ra sao ngay lúc này.

![Dashboard real-time trước khi có event mới](../docs/img/tuan-realtime-web-1-truoc.jpg){#fig:rt-before width=12}

![Dashboard real-time sau khoảng ba phút](../docs/img/tuan-realtime-web-2-sau.jpg){#fig:rt-after width=12}

@fig:rt-before và @fig:rt-after là hai ảnh chụp dashboard cách nhau khoảng ba phút, trong lần thử 23/11/2026; giữa hai lần chụp nhóm có đổi tiêu đề biểu đồ sang tiếng Việt. Số GMV và số đơn tăng theo luồng: tổng số đơn từ 10.515K lên 10.633K, tổng GMV từ 94.80 lên 95.80 tỷ đồng. Trục thời gian hiện giờ UTC. Microsoft đã báo: từ 31/10/2027 không tạo mới được streaming dataset, và job Stream Analytics có output Power BI sẽ bị dừng. Microsoft đề xuất thay bằng Real-Time Intelligence trong Microsoft Fabric [@ms-pbi-streaming; @ms-asa-pbi-output]. Trong thời gian đồ án, tính năng vẫn dùng được.

### Báo cáo lịch sử bốn trang {#sec:pbi-report}

Báo cáo lịch sử đọc star schema của lớp gold (@sec:flat-star); riêng trang 4 đọc thêm bảng `dbo.alerts`. Các chỉ số dùng chung viết bằng DAX: GMV, số đơn (`DISTINCTCOUNT` của `order_id`), giá trị trung bình mỗi đơn, tỷ lệ chuyển đổi (số phiên có mua chia số phiên có xem) và số đơn gắn cờ gian lận (@tbl:pages).

Table: Bốn trang của báo cáo lịch sử {#tbl:pages widths=3,6,5,3}
| Trang | Nội dung | Câu hỏi trả lời | Ứng với rubric |
|---|---|---|---|
| 1. Tổng quan | GMV, số đơn, giá trị trung bình mỗi đơn, tỷ lệ chuyển đổi; GMV và số đơn theo ngày; GMV theo sàn | Đợt sale đạt bao nhiêu, sàn nào dẫn đầu | Trang tổng quan |
| 2. Sản phẩm và danh mục | Cơ cấu GMV theo danh mục (bấm xuống cấp 2), top 10 thương hiệu, top 10 sản phẩm | Bán chạy nhóm hàng nào, thương hiệu nào | Trang chi tiết |
| 3. Sàn và tỉnh | Bản đồ GMV theo tỉnh, bảng GMV theo sàn và miền | Doanh thu đến từ vùng nào | Filter 1 (sàn, miền) |
| 4. Gian lận và sự cố | Đơn gắn cờ, số cảnh báo, bảng cảnh báo, so sánh nhãn với số đối tượng bị cảnh báo theo luật | Hệ thống bắt được gì, có khớp nhãn không | Filter 2 (luật cảnh báo) |

Trang nào cũng có hàng nút sang ba trang còn lại, và bộ lọc thời gian, sàn. Trang 1 và 2 có thêm bộ lọc danh mục.

![Trang 1: tổng quan (15–22/11/2026)](../docs/img/tuan-trang1.jpg){#fig:pbi-p1 width=15}

@fig:pbi-p1 là trang tổng quan, lọc từ 15 đến 22/11/2026. Trên cùng là bốn thẻ số (GMV khoảng 59 tỷ VND, khoảng 6 nghìn đơn, tỷ lệ chuyển đổi 5.04%). Tiếp theo là GMV và số đơn theo ngày chạy, GMV theo sàn, và hàng nút điều hướng ở dưới. Trên Power BI, nhãn bn là tỷ VND.

![Trang 2: sản phẩm, danh mục (15–21/11/2026)](../docs/img/tuan-trang2.jpg){#fig:pbi-p2 width=15}

Trên @fig:pbi-p2 (lọc từ 15 đến 21/11/2026), nhóm electronics chiếm 30.7 trong 42.0 tỷ VND GMV (khoảng 73%), và Apple đứng đầu về thương hiệu. Danh mục và thương hiệu lấy từ dữ liệu REES46 thật.

![Trang 3: sàn và tỉnh (15–21/11/2026)](../docs/img/tuan-trang3.jpg){#fig:pbi-p3 width=15}

@fig:pbi-p3 đặt bản đồ tỉnh cạnh bảng sàn theo miền, lọc từ 15 đến 21/11/2026. Tổng là 42.0 tỷ VND: miền Nam 15.9 tỷ, miền Bắc 14.7 tỷ, miền Trung 11.4 tỷ; Shopee chiếm 26.1 tỷ (khoảng 62%). Các số này khớp với tỷ lệ nhóm gán khi làm giàu dữ liệu (Shopee 60%, tỉnh theo dân số). Sàn và tỉnh là phần giả lập, nên phân bổ theo sàn và miền chỉ phản ánh giả định của nhóm, không phải thị trường thật. Báo cáo dùng các phân bổ này để kiểm mô hình và phân quyền, không để rút ra kết luận kinh doanh. Banner trên bản đồ báo loại visual này sắp ngừng hỗ trợ. Đây là hạn chế đã biết; nếu dùng lâu dài cần đổi sang visual bản đồ khác.

![Trang 4: gian lận và sự cố (chụp 23/11/2026)](../docs/img/tuan-trang4.jpg){#fig:pbi-p4 width=15}

@fig:pbi-p4 có bốn thẻ số (87 đơn gắn cờ gian lận, tỷ lệ 1.50%, 69 cảnh báo, khoảng 7 nghìn event đến trễ), bảng danh sách cảnh báo, và một biểu đồ. Biểu đồ đặt số event gian lận theo nhãn của từng kịch bản cạnh số đối tượng bị cảnh báo theo từng luật. Ảnh chụp ngày 23/11/2026, trước khi nhóm sửa biểu đồ theo kịch bản: biểu đồ trong ảnh đếm event, còn thẻ số đếm đơn. Hai số trên biểu đồ khác đơn vị (event so với người dùng, thiết bị, sản phẩm), vì bảng cảnh báo không có `order_id`; trang chỉ so được theo loại. Luật `payment_outage` không có nhãn trên từng event, nên cột nhãn của luật này để trống. Trang này giúp nhìn precision bằng mắt; số chính xác nằm ở @sec:eval.

### Chia sẻ và RLS {#sec:rls}

Phân quyền theo dòng (RLS) đặt trên semantic model, có sáu vai trò (@tbl:rls). Mỗi vai trò là một bộ lọc trên bảng dimension. Bộ lọc tự lan xuống bảng fact, nên áp cho mọi trang.

Table: Sáu vai trò RLS {#tbl:rls widths=3,6,4}
| Vai trò | Bảng và cột lọc | Giá trị |
|---|---|---|
| Shopee, Tiki, Lazada | `dim_channel[channel]` | `shopee`, `tiki`, `lazada` |
| Bac, Trung, Nam | `dim_province[region]` | `bac`, `trung`, `nam` |

![Gán thành viên vào vai trò RLS Shopee](../docs/img/tuan-rls-security-shopee-thang.jpg){#fig:rls-assign width=10}

Nhóm kiểm theo hai cách. Cách một là xem theo vai trò (View as trong Desktop, Test as role trên service): cùng một báo cáo, vai trò Shopee chỉ thấy số của sàn Shopee (@fig:rls-shopee), vai trò Bac chỉ thấy các tỉnh miền Bắc (@fig:rls-bac). Cách hai là gán tài khoản thật của hai thành viên vào vai trò Shopee và Tiki (@fig:rls-assign).

![Trang 1 khi xem với vai trò Shopee](../docs/img/tuan-rls-shopee-trang1.jpg){#fig:rls-shopee width=12}

![Trang 3 khi xem với vai trò Bac](../docs/img/tuan-rls-bac-trang3.jpg){#fig:rls-bac width=12}

Trên @fig:rls-bac cũng có banner báo visual bản đồ sắp ngừng hỗ trợ, là hạn chế đã nói ở @sec:pbi-report.

Báo cáo lịch sử và dashboard real-time được gói thành một Power BI App. Người xem có quyền Viewer trong workspace (@fig:workspace): chỉ xem, không sửa. Họ phải thuộc một vai trò RLS, nếu không sẽ thấy dữ liệu rỗng. App là bản chụp lúc xuất bản, nên mỗi lần publish lại báo cáo thì phải cập nhật App.

![Phân quyền trong workspace Power BI](../docs/img/tuan-workspace.jpg){#fig:workspace width=5}

Có hai hạn chế. RLS chỉ áp cho người có quyền Viewer; Admin, Member và Contributor của workspace luôn thấy hết dữ liệu [@ms-pbi-rls], nên phải kiểm bằng tài khoản Viewer. Bảng `dbo.alerts` không có cột sàn hay miền, nên trang 4 luôn hiện mọi cảnh báo.

### Xem trên điện thoại {#sec:mobile}

Cả bốn trang có bố cục riêng cho điện thoại: thẻ số xếp dọc, biểu đồ rộng bằng màn hình, bảng vuốt ngang được, vẫn giữ hàng nút điều hướng và bộ lọc. Nhóm thử trên ứng dụng Power BI của một điện thoại thật (@fig:mobile-p1). Dashboard real-time cũng xem được trên điện thoại (@fig:mobile-rt).

![Trang 1 trên điện thoại (locale tiếng Việt, dấu phẩy thập phân)](../docs/img/tuan-mobile-trang1-a.jpg){#fig:mobile-p1 width=5.5}

![Real-time trên điện thoại (locale tiếng Việt)](../docs/img/tuan-realtime-phone.jpg){#fig:mobile-rt width=5.5}

## Demo {#sec:demo}

Video demo dài khoảng 3 phút, quay trong một lượt chạy thật trên cloud. Màn hình chia năm ô: producer, Grafana, dashboard real-time của Power BI, metric của Stream Analytics và Telegram (@fig:demo). Trong video, cảnh báo bot, săn voucher, sai giá và sự cố thanh toán lần lượt về Telegram. Thời gian phát hiện lấy từ lượt chạy 22/11 (@tbl:detect), không đo trong buổi quay demo. Đường dẫn video nằm ở Phụ lục B.

![Bố cục màn hình trong video demo](../slides/img/demo-layout.png){#fig:demo width=13}

# QUẢN LÝ DỰ ÁN, CHI PHÍ VÀ GIỚI HẠN {#sec:pm}

## Làm việc chung trên một tài nguyên cloud {#sec:teamwork}

Cả bốn người làm trên cùng một resource group. Ba thành viên có quyền Contributor; quyền dữ liệu cấp theo việc của từng người (@tbl:iam). Phần lớn hạ tầng do Terraform quản lý, dùng chung một state có khóa. Các chỗ tạo hoặc chỉnh tay được ghi ở @sec:iac.

Nhóm quản lý việc trên GitHub:

- Issue: mỗi issue có người lo, milestone theo tuần, việc phải chờ (gắn bằng quan hệ blocked by của GitHub) và điều kiện xong. Issue trễ giữ nguyên milestone cũ để thấy tiến độ thật, không dời sang tuần sau.
- Kanban: một GitHub Project theo dõi trạng thái từng issue (@fig:gh-project).
- Pull request: không ai commit thẳng vào nhánh chính. @fig:gh-ruleset cho thấy ba quy tắc của ruleset: bắt buộc pull request, bắt buộc status check, chặn force push. Theo cấu hình repo, pull request cần một lượt duyệt, hai check bắt buộc là `lint-test` và `tf-validate`, và nhánh chính không xóa được.
- CODEOWNERS: mỗi thư mục có chủ và một người duyệt dự phòng; pull request sửa thư mục nào thì tự mời người đó duyệt.
- Duyệt là kiểm chứng: người duyệt chạy lại test, chạy lại script để so kết quả, chạy `terraform plan` thật, không tin số ghi trong mô tả pull request.

![Bảng kanban trên GitHub Project](../docs/images/github-project.png){#fig:gh-project width=12}

![Ruleset bảo vệ nhánh chính](../slides/img/crop/github-ruleset.png){#fig:gh-ruleset width=12}

Số issue ở @tbl:milestones lấy ngày 05/12/2026, sau khi nộp báo cáo. Số pull request và lượt duyệt lấy ngày 24/11/2026: tổng cộng 41 pull request, 40 cái đã merge. Pull request đã merge chia theo người viết: 17, 12, 6 và 5. Có 22 lượt duyệt đồng ý và 6 lượt yêu cầu sửa.

Table: Issue theo milestone (ngày 05/12/2026) {#tbl:milestones widths=4,3,3,3}
| Milestone | Hạn | Đã đóng | Còn mở |
|---|---|---:|---:|
| Tuần 1 | 02/11 | 21 | 0 |
| Tuần 2 | 09/11 | 19 | 0 |
| Tuần 3 | 16/11 | 13 | 0 |
| Tuần 4 | 23/11 | 17 | 0 |
| Tổng | | 70 | 0 |

Ngày bảo vệ 24/11/2026 còn bảy issue mở ở Tuần 4, đều thuộc báo cáo, benchmark, buổi chạy demo và slide (@fig:gh-project chụp lúc đó). Các issue này đóng dần đến khi nộp báo cáo.

## Chi phí thực tế {#sec:cost}

Chi phí lấy từ Cost Management, phạm vi resource group, loại chi phí thực tế của tháng 11/2026 (@tbl:cost). Số của Cost Management về trễ: tài liệu ghi tới 72 giờ với gói trả theo mức dùng, và Azure for Students nằm trong bảng offer chưa được hỗ trợ, kèm lưu ý số liệu lịch sử của gói dùng credit có thể không khớp hóa đơn [@ms-cost-mgmt]. Dù vậy nhóm vẫn đọc được số. Số trong bảng lấy bằng truy vấn Cost Management API ngày 04/12/2026, khi tháng đã hết để số về đủ; lệnh truy vấn nằm trong tài liệu của repo.

Table: Chi phí tháng 11/2026 theo dịch vụ {#tbl:cost widths=6,3,7}
| Dịch vụ | USD | Ghi chú |
|---|---:|---|
| Event Hubs | 1.085 | tính theo giờ tồn tại |
| Stream Analytics | 0.661 | theo giờ chạy (quan sát hóa đơn của nhóm) |
| Synapse Analytics | 0.366 | tính theo dữ liệu quét |
| Storage | 0.235 | chủ yếu thao tác đọc |
| SQL Database, Functions | 0 | free offer, free grant |
| **Tổng** | **2.347** | Cost Management, lấy ngày 04/12/2026 |

Tổng chi phí bằng khoảng 7.8% budget 30 USD mỗi tháng. Hai dịch vụ tính theo giờ chiếm khoảng 74% tổng. Event Hubs tính khi namespace còn tồn tại. Stream Analytics tính theo số streaming unit trong mỗi giờ job chạy (giá niêm yết 0.4344 USD/SU-giờ, tức khoảng 0.145 USD mỗi giờ ở 1/3 SU [@ms-asa-pricing; @ms-retail-prices]). Theo nhóm quan sát, Stream Analytics chỉ tốn tiền trong những giờ job chạy. Synapse tăng mạnh sau 21/11, cùng lúc lượt đọc Storage tăng. Có thể do Power BI làm mới và truy vấn view gold đọc nhiều file Parquet nhỏ; nhóm chưa kiểm từng truy vấn.

![Chi phí theo dịch vụ, chụp ngày 24/11/2026](../docs/images/cost-by-service.png){#fig:cost width=12}

@fig:cost chụp ngày 24/11/2026, khi tổng là 2.14 USD. Bảng lấy ngày 04/12, nên có thêm chi phí buổi quay demo và phần số Cost Management về trễ.

Theo số ngày 24/11, chi phí dồn vào bảy ngày có buổi test: test đầu cuối 14 đến 17/11, test cảnh báo 21/11, chạy tổng 22/11 và thử dashboard real-time 23/11. Bài học lớn nhất là ngày 15 đến 16/11. Sau khi chạy `apply` qua CI, nhóm quên hủy Event Hubs; namespace sống 26.5 giờ, tốn khoảng 0.80 USD, gần 40% chi phí tính đến 24/11. Nếu quên Stream Analytics cả tuần thì tốn khoảng 24 USD theo giá niêm yết, gần hết budget. Từ đó buổi test nào cũng kết thúc bằng ba bước kiểm ở @sec:ops. Các tài nguyên không tốn tiền khi rảnh (Functions, SQL free offer, Synapse serverless, storage) được giữ nguyên; chỉ Event Hubs và Stream Analytics bị bật tắt.

![Budget 30 USD và các mức cảnh báo](../slides/img/crop/budget.png){#fig:budget width=10}

Budget `budget-megasale` đặt 30 USD mỗi tháng, gửi email ở mức 50%, 80%, 100% và theo dự báo (@fig:budget). Azure SQL dùng free offer: mỗi tháng 100,000 vCore-giây và 32 GB dữ liệu. Hết hạn mức thì database tự tạm dừng tới tháng sau, không tính tiền [@ms-sql-free]. Ngày 24/11 database còn 82,953 vCore-giây, tức đã dùng khoảng 17% hạn mức (@fig:sql-free).

![Hạn mức còn lại của Azure SQL free offer](../slides/img/crop/sql-free.png){#fig:sql-free width=11}

## Quota và giới hạn {#sec:quota}

Mỗi giới hạn dưới đây đều dẫn tới một lựa chọn thiết kế (@tbl:quota).

Table: Giới hạn và cách nhóm xử lý {#tbl:quota widths=4,5,7}
| Giới hạn | Giá trị | Ảnh hưởng và cách xử lý |
|---|---|---|
| Event Hubs Standard, 1 TU | Vào 1 MB/s hoặc 1,000 event/s; ra 2 MB/s hoặc 4,096 event/s [@ms-eh-scale] | Giữ hệ số phát lại `--speed` tối đa 4 (đỉnh khoảng 970 event/s) |
| Receiver trên mỗi partition | Tối đa 5 receiver non-epoch đồng thời trong một consumer group [@ms-eh-quotas] | Query đọc input một lần trong `WITH` rồi tách nhánh |
| Stream Analytics StandardV2 | Tối thiểu 1/3 SU | Dùng mức nhỏ nhất, đủ cho lưu lượng test |
| Azure SQL free offer | 100,000 vCore-giây và 32 GB mỗi tháng [@ms-sql-free] | Grafana chỉ bật khi cần để database tự tạm dừng |
| Telegram bot trong nhóm | Không quá 20 tin mỗi phút [@telegram-faq] | Function gộp lô thành một tin, chặn lặp 10 phút |
| Region của Azure for Students | 5 region được phép | Chặn sẵn trong biến Terraform; chọn japaneast |
| Power BI Pro dùng thử | Tới khoảng 18/12/2026 | Demo và nộp báo cáo trước ngày này |
| Budget | 30 USD mỗi tháng | Hủy Event Hubs, dừng Stream Analytics sau mỗi buổi test |

Đồ án không tạo máy ảo, nên không phải lo quota vCPU theo region.

# KẾT LUẬN {#sec:conclusion}

## Trả lời câu hỏi nghiên cứu

Câu trả lời cho ba câu hỏi ở @sec:questions, bằng số đo của nhóm, nằm ở @tbl:answers.

Table: Trả lời ba câu hỏi nghiên cứu {#tbl:answers widths=4,9,3}
| Câu hỏi | Trả lời | Mục |
|---|---|---|
| 1. Phát hiện nhanh và đúng đến đâu? | Độ trễ xử lý ước tính khoảng 250 ms; KPI hiện sau 1 đến 3 phút. Luật 1 đến 3: precision và recall 100%, cảnh báo sau 31 đến 46 giây. Luật 4: bắt sự cố thật về 0 sau 1 phút 41 giây, bỏ sót sự cố giảm 40% | @sec:latency, @sec:eval |
| 2. Lưu thế nào để đọc nhanh và rẻ? | Parquet nhỏ hơn CSV nén 58%, đọc nhanh hơn 1.9 đến 5 lần; phân vùng theo giờ giảm dữ liệu quét từ 47 MB xuống 16 MB; CETAS giảm 71.9% số file. Ở khoảng 1 GB, laptop nhanh hơn Synapse serverless (2.37 s so với 86.6 s) | @sec:storage, @sec:laptop-cloud |
| 3. Tốn bao nhiêu, vướng giới hạn nào? | 2.347 USD cho tháng 11/2026; 1 TU Event Hubs giới hạn tốc độ phát lại ở mức 4 lần nhịp gốc; giới hạn receiver, Telegram và free offer SQL đều dẫn tới quyết định thiết kế cụ thể | @sec:cost, @sec:quota |

Với đoạn mất đơn thật kiểu 14/11/2019, luật 4 báo đúng sau 1 phút 41 giây trên trục event time (cộng thêm độ trễ pipeline khoảng 250 ms), thay vì sáng hôm sau. Cả đồ án tốn vài USD. Nhưng mục tiêu này mới đạt một phần: luật 4 vẫn bỏ sót khi đơn giảm 40%.

## Hạn chế

- Chưa đo tốc độ đọc từ Event Hubs.
- Độ trễ end-to-end là cộng hai phép đo riêng; độ trễ theo region mới đo hai lần mỗi region. Chưa giải thích được vì sao metric `InputEvents` lớn hơn số event gửi.
- Luật 4 bỏ sót sự cố chỉ làm đơn giảm một phần, và chỉ báo một lần khi sự cố kéo dài. Luật 1 có thể bỏ lọt khi ranh giới cửa sổ cắt đôi bot.
- Gian lận do nhóm tự tạo và khá mạnh; kết quả 100% chưa chứng minh được với gian lận thật. Luật 2 chưa kiểm được khả năng báo nhầm khi nhiều người dùng chung thiết bị.
- Sàn và tỉnh là dữ liệu giả lập, nên phân bổ theo sàn và miền trong báo cáo không nói gì về thị trường thật.
- `dim_date` chỉ có những giờ có event. Lớp gold là view đọc `silver.events`, nên lần đọc nào cũng quét toàn bộ lịch sử, không tỉa phân vùng.
- Grafana chạy trên máy cá nhân; streaming dataset của Power BI sẽ ngừng tạo mới từ 31/10/2027.
- Không biết nguyên nhân sự cố trong dữ liệu REES46.

## Hướng phát triển

- Chạy lại luật 4 với độ tin cậy 70, thêm luật so số đơn với trung bình trượt hoặc đếm đơn theo cách thanh toán; đổi luật 1 sang cửa sổ hopping.
- Chạy kịch bản gian lận yếu hơn, ở nhiều vị trí so với ranh giới cửa sổ, để chỉnh ngưỡng.
- Chuyển dashboard real-time sang Real-Time Intelligence trong Microsoft Fabric trước mốc ngừng streaming dataset.
- Đưa Grafana lên dịch vụ cloud và dùng managed identity thay cho client secret.
- Đo tốc độ đọc Event Hubs và đo độ trễ end-to-end trên một đồng hồ duy nhất.
- Đưa bước gộp file bằng CETAS vào lịch chạy định kỳ.

#! TÀI LIỆU THAM KHẢO

[[REFS]]

##* Phụ lục A. Đối chiếu tiêu chí đánh giá

Table: Tiêu chí rubric và mục tương ứng {#tbl:rubric widths=2,7,7}
| STT | Tiêu chí | Mục trong báo cáo |
|---|---|---|
| 1.1 | Loại bài toán | @sec:problem |
| 1.2 | Loại dữ liệu | @sec:data |
| 1.3 | Kích thước dữ liệu; máy truyền thống so với cloud | @sec:data, @sec:laptop-cloud |
| 1.4 | Thành phần cloud theo IaaS, PaaS, FaaS, SaaS | @sec:service-models, @sec:theory-cloud |
| 2.1 | Lý thuyết định dạng lưu trữ | @sec:theory-storage |
| 2.2 | Lý thuyết xử lý luồng | @sec:theory-stream, @sec:theory-eval |
| 2.3 | Các dịch vụ cloud sử dụng | @sec:theory-services |
| 3.1 | Tốc độ đọc, ghi | @sec:throughput |
| 3.2 | Luồng ETL tự động | @sec:etl, @sec:star |
| 3.3 | Độ trễ theo region | @sec:latency |
| 3.4 | Tối ưu lưu trữ và tốc độ đọc, ghi | @sec:storage |
| 4.1 | Dashboard trên SaaS, 4 trang, điều hướng | @sec:pbi-report |
| 4.2 | Cập nhật dữ liệu tức thời | @sec:pbi-realtime |
| 4.3 | Chia sẻ và phân quyền theo nhóm người xem | @sec:rls |
| 4.4 | Xem trên điện thoại | @sec:mobile |
| 5.1 | Word, PowerPoint, demo | Báo cáo này; slide thuyết trình ngày 24/11/2026; video demo ở @sec:demo |
| 5.2 | Quản lý dự án trên cloud, chi phí, quota | @sec:teamwork, @sec:cost, @sec:quota |

##* Phụ lục B. Mã nguồn và video demo

- Mã nguồn: <https://github.com/ThSonDev/IS402.R11-ecommerce-realtime-data-pipeline>
- Video demo: <https://drive.google.com/file/d/1qTaF6I3mnEb7m_zcp8hlBYxMKpLnOIlZ/view?usp=sharing>

