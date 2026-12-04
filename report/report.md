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

Nhóm xin cảm ơn ThS. Hà Lê Hoài Trung đã hướng dẫn và góp ý trong suốt quá trình thực hiện đồ án.

-> TP. Hồ Chí Minh, tháng 12 năm 2026

-> Nhóm thực hiện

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

Đồ án xây dựng một trung tâm giám sát Mega Sale real-time cho một thương hiệu điện tử giả định bán trên Shopee, Lazada và Tiki. Dữ liệu là log hành vi thật REES46 tháng 11/2019 (67.5 triệu event, 1.19 GB Parquet), được làm giàu theo bối cảnh Việt Nam và phát lại thành luồng event, kèm bốn kịch bản gian lận có nhãn: bot gom hàng, săn voucher, sai giá và sự cố thanh toán. Bộ dữ liệu có hai khoảng mất đơn thật, dài nhất khoảng 38 giờ từ ngày 14/11/2019, trong khi lượt xem vẫn chạy.

Producer gửi event qua giao thức Kafka vào Azure Event Hubs. Một query Azure Stream Analytics tính KPI theo cửa sổ một phút, chạy bốn luật và ghi ra bảy đích: Power BI real-time, Azure SQL cho Grafana, Azure Functions gửi cảnh báo Telegram, và data lake Parquet. Synapse serverless dựng các lớp silver và gold dạng star schema cho báo cáo Power BI bốn trang có phân quyền theo sàn và miền. Toàn bộ hạ tầng được khai báo bằng Terraform và triển khai qua GitHub Actions đăng nhập bằng OIDC.

Kết quả chính:

- Độ trễ từ producer tới lúc Stream Analytics xử lý ước tính khoảng 250 ms; KPI hiện trên dashboard sau 1 đến 3 phút do chủ động chờ event trễ 60 giây.
- Ba luật đầu đạt precision và recall 100% trên các kịch bản có nhãn, cảnh báo trong vòng một phút. Luật 4 báo đúng đoạn mất đơn thật sau 1 phút 41 giây nhưng bỏ sót sự cố giả lập giảm 40%.
- Parquet nhỏ hơn CSV nén khoảng 58% và đọc nhanh hơn 1.9 đến 5 lần; với khoảng 1 GB, laptop vẫn nhanh hơn Synapse serverless.
- Tổng chi phí tháng 11/2026 là 2.347 USD trên budget 30 USD.

# GIỚI THIỆU BÀI TOÁN {#sec:intro}

## Bối cảnh {#sec:context}

Bộ dữ liệu nhóm dùng có một sự cố thật. Ngày 14/11/2019, từ khoảng 18:10 UTC (purchase cuối cùng lúc 18:09:37), số đơn mua mỗi phút của cửa hàng rơi về 0 và giữ ở 0 khoảng 38 giờ, tới 08:32 ngày 16/11. Trong cùng khoảng đó lượt xem vẫn chạy đều, khoảng 150,000 đến 340,000 lượt mỗi giờ. Một đoạn thứ hai, dài khoảng 12 giờ, xảy ra từ 15:34 ngày 16/11 đến 03:43 ngày 17/11. Dữ liệu không ghi nguyên nhân nên nhóm không suy đoán; nhóm chỉ dùng hiện tượng này làm phép thử cho hệ thống.

![Lượt xem và đơn mua mỗi phút quanh sự cố 14/11/2019](../slides/img/charts/eda-incident-14-11.png){#fig:incident width=14}

@fig:incident cho thấy hai đường tách nhau: lượt xem giảm rồi hồi lại, còn đơn mua nằm ở 0 sau 18:10. Người xem chỉ đọc báo cáo tổng hợp cuối ngày sẽ biết chuyện này vào sáng hôm sau. Với một đợt sale, mỗi phút không có đơn có thể là doanh thu bị mất. Câu hỏi khởi đầu của đồ án vì vậy rất cụ thể: làm sao biết sự cố như thế trong vài phút thay vì vài giờ.

## Bài toán và loại bài toán {#sec:problem}

Nhóm đặt bài toán là một trung tâm giám sát Mega Sale real-time cho một thương hiệu điện tử giả định, bán cùng lúc trên Shopee, Lazada và Tiki. Hệ thống phục vụ ba nhóm người dùng, mỗi nhóm cần một cách xem khác nhau (@tbl:users).

Table: Người dùng của hệ thống và nhu cầu {#tbl:users widths=4,7,5}
| Người dùng | Cần biết | Xem ở đâu |
|---|---|---|
| Đội vận hành (war room) | Đơn mỗi phút, độ trễ pipeline, cảnh báo gian lận và sự cố | Grafana, tin nhắn Telegram |
| Ban giám đốc, kinh doanh | GMV, số đơn, phễu mua hàng, sản phẩm bán chạy | Power BI (real-time và lịch sử) |
| Quản lý từng sàn, từng miền | Chỉ số liệu của sàn hoặc miền mình phụ trách | Power BI App, có phân quyền theo dòng |

Rubric chia bài toán thành bốn nhóm: thu thập, xử lý, lưu trữ và trực quan. Đồ án có cả bốn, nhưng trọng tâm là xử lý luồng: dữ liệu được tính ngay khi đến, theo từng cửa sổ một phút (@tbl:problem-type).

Table: Bài toán theo bốn nhóm của rubric {#tbl:problem-type widths=3,8,5}
| Nhóm | Phần việc trong đồ án | Thành phần chính |
|---|---|---|
| Thu thập | Phát lại log thành luồng event JSON, gửi lên cloud | Producer Python, Event Hubs |
| Xử lý (chính) | KPI theo phút, bốn luật phát hiện gian lận và sự cố | Stream Analytics, Functions |
| Lưu trữ | Lưu event thô dạng Parquet, KPI và cảnh báo cho vận hành | ADLS Gen2, Synapse serverless, Azure SQL |
| Trực quan | Dashboard vận hành, dashboard real-time, báo cáo lịch sử bốn trang | Grafana, Power BI |

Ngoài số liệu kinh doanh, hệ thống canh bốn loại rủi ro hay gặp trong ngày sale. Mỗi rủi ro ứng với đúng một luật (@tbl:risks). Nhóm chỉ làm bốn luật này để đo được độ đúng của từng luật bằng số.

Table: Bốn rủi ro và luật tương ứng {#tbl:risks widths=3,7,4,2}
| Rủi ro | Biểu hiện và thiệt hại | Luật (`rule_name`) | Mục |
|---|---|---|---|
| Bot gom hàng | Một tài khoản đặt hàng loạt đơn trong một phút để gom hàng giá sale; khách thật hết hàng | `bot` | 1 |
| Săn voucher | Nhiều tài khoản mới trên cùng một thiết bị cùng dùng voucher người mới; mất tiền khuyến mãi | `multi_account` | 2 |
| Sai giá | Sản phẩm bị cấu hình giá thấp hơn nhiều so với giá thường bán; bán lỗ từng đơn | `price_glitch` | 3 |
| Sự cố thanh toán | Số đơn mỗi phút tụt đột ngột trong khi lượt xem vẫn bình thường; mất doanh thu từng phút | `payment_outage` | 4 |

## Mục tiêu và câu hỏi nghiên cứu {#sec:questions}

Mục tiêu của đồ án là dựng một pipeline chạy thật trên Azure: nhận luồng event, tính KPI theo phút, chạy bốn luật, gửi cảnh báo, lưu lịch sử cho báo cáo có phân quyền, và đo được từng phần bằng số. Nhóm đặt ba câu hỏi để định hướng các phép đo:

1. Pipeline trên cloud phát hiện bốn loại sự cố nhanh đến đâu và đúng đến đâu (độ trễ, precision và recall)?
2. Nên lưu dữ liệu thế nào để đọc lại lịch sử nhanh và rẻ (định dạng file, phân vùng, laptop so với cloud)?
3. Chạy hệ thống này trên tài khoản Azure for Students tốn bao nhiêu và vướng những giới hạn nào?

Ba câu hỏi được trả lời bằng số ở @sec:conclusion.

## Dữ liệu {#sec:data}

### Nguồn và loại dữ liệu

Dữ liệu hành vi lấy từ bộ REES46 tháng 11/2019, công bố trên Kaggle [@rees46; @rees46-platform]. Đây là log hành vi thật của một cửa hàng trực tuyến đa ngành hàng. Mỗi dòng là một hành động `view`, `cart` hoặc `purchase`, gồm 9 cột: thời điểm, loại event, mã sản phẩm, mã và tên danh mục, thương hiệu, giá (USD), mã người dùng và mã phiên. Theo cách phân loại của rubric, dữ liệu thuộc loại Dataset. Nhóm không có nguồn đơn hàng thật nên phát lại bộ dữ liệu này thành một luồng event, giữ đúng nhịp thời gian gốc.

Dữ liệu đưa vào pipeline là dạng lai, gồm ba phần:

- Hành vi thật của REES46: ai xem, thêm giỏ, mua sản phẩm nào, lúc nào.
- Phần làm giàu theo bối cảnh Việt Nam do nhóm giả lập: sàn bán (Shopee 60%, Lazada 30%, Tiki 10%), 34 tỉnh thành sau sắp xếp năm 2025 theo trọng số dân số, thiết bị, tài khoản mới (3%), phương thức thanh toán, voucher (20% số đơn) và giá VND theo tỷ giá cố định 25,850 VND/USD. Mọi giá trị giả lập được sinh bằng hàm băm có seed, nên chạy lại cho kết quả y hệt.
- Kịch bản gian lận do nhóm chèn vào, có nhãn `is_fraud` và `scenario`, cùng một phần event cố ý gửi trễ (`is_late`). Nhãn chỉ dùng để chấm điểm luật.

Sau khi làm giàu, mỗi event là một bản ghi JSON 22 trường. Cấu trúc đầy đủ và một event mẫu nằm ở @sec:contract.

### Kích thước dữ liệu

@tbl:data-size tóm tắt kích thước dữ liệu. Bản gốc ở mức GB. Khi phát lại cả tháng dưới dạng JSON đã làm giàu, lượng dữ liệu đi qua pipeline vào khoảng 43 GB.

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

Dữ liệu có hai đặc điểm làm nó hợp với bài toán. Thứ nhất, có một đợt sale thật từ 15 đến 17/11: riêng ngày 17/11 có khoảng 185 nghìn purchase, gấp khoảng 8 lần ngày thường. Thứ hai, có hai khoảng mất đơn đã nêu ở @sec:context. Cả hai thấy rõ trên @fig:month.

![Số purchase theo giờ trong tháng 11/2019](../slides/img/charts/eda-purchases-month.png){#fig:month width=13}

Dữ liệu cũng có một số điểm phải xử lý trước khi phát lại: 100,519 dòng trùng hoàn toàn, 188,088 dòng giá bằng 0 (chỉ ở `view` và `cart`), 32.44% dòng thiếu danh mục và 13.66% thiếu thương hiệu. Bộ dữ liệu chỉ chính xác đến giây, nên các event cùng giây được sắp theo thứ tự phễu view, cart, purchase.

### Máy thường và hệ thống cloud {#sec:laptop-cloud}

Để so sánh máy truyền thống với cloud, nhóm chạy cùng một truy vấn tổng hợp trên toàn bộ file Parquet 1.19 GB: gom theo ngày và loại event, tính số event, số người dùng khác nhau và doanh thu. Mọi nơi chạy cho cùng kết quả (89 dòng, 67,501,979 event, doanh thu 275,194,890.50 USD). Thời gian là trung vị 3 lần sau một lần chạy làm nóng (@tbl:laptop-cloud).

Table: Cùng một truy vấn trên laptop và Synapse serverless {#tbl:laptop-cloud widths=7,4,5}
| Nơi chạy | Cấu hình | Thời gian |
|---|---|---:|
| Laptop 1 (Ryzen 9 7945HX, DuckDB) | 32 luồng | 0.56 s |
| Laptop 1 | 4 luồng | 1.66 s |
| Laptop 1 | 1 luồng | 7.11 s |
| Laptop 2 (Core i7-11800H, DuckDB) | 16 luồng | 2.37 s |
| Synapse serverless, japaneast | tự co giãn | 86.6 s (lần đầu 102.3 s) |

![Thời gian cùng truy vấn trên laptop và Synapse](../slides/img/charts/benchmark-laptop-synapse.png){#fig:laptop-cloud width=11}

Kết quả đi ngược kỳ vọng thông thường: với khoảng 1 GB, laptop nhanh hơn Synapse serverless khoảng 36 lần (2.37 s so với 86.6 s), như @fig:laptop-cloud cho thấy. Mỗi lần chạy, Synapse chỉ quét 330 MB vì Parquet cho phép đọc đúng 4 cột cần dùng, nhưng lại di chuyển 1,488 MB dữ liệu giữa các node. Nhóm cho rằng phép đếm người dùng khác nhau buộc Synapse chia lại dữ liệu, cộng thêm chi phí khởi động truy vấn phân tán; giả thuyết này chưa được kiểm chứng bằng một truy vấn không có phép đếm khác nhau.

Ở kích thước này, một máy mạnh thắng về tốc độ một lần chạy. Lợi thế của cloud trong đồ án nằm ở chỗ khác:

- Không phải mua và giữ máy. Mỗi lần tổng hợp cả tháng trên Synapse tốn khoảng 0.011 USD.
- Hệ thống chạy liên tục và nhận luồng dữ liệu từ xa, không phụ thuộc máy của thành viên nào đang bật.
- Nhiều người (Power BI, bốn thành viên) cùng đọc một nguồn dữ liệu.
- Khi dữ liệu vượt RAM và ổ đĩa của một máy (phát lại cả tháng đã khoảng 43 GB JSON), nhóm kỳ vọng cùng truy vấn vẫn chạy mà không phải sửa; điều này chưa được kiểm với dữ liệu vượt RAM.

Cách đo chi tiết và các tối ưu lưu trữ khác nằm ở @sec:storage.

## Các thành phần cloud và mô hình dịch vụ {#sec:service-models}

Nhóm xếp các thành phần theo ba mô hình dịch vụ của NIST [@nist800145] và FaaS là dạng serverless dựa trên hàm. Không có thành phần nào thuộc IaaS: đồ án không tạo máy ảo, nên nhóm không phải cài hệ điều hành hay vá máy chủ (@tbl:services).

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

Một vài chỗ xếp nhóm có thể bàn thêm. Synapse serverless tính tiền theo dữ liệu quét, gần với cách tính của FaaS, nhưng bản chất là engine truy vấn do Azure quản lý nên nhóm xếp vào PaaS. Event Hubs xếp PaaS vì namespace bị tính tiền theo giờ tồn tại, kể cả khi không có event [@ms-eh-scale; @ms-retail-prices]. Một số tài liệu xếp lưu trữ vào IaaS; nhóm xếp ADLS Gen2 vào PaaS vì chỉ dùng API và quyền truy cập, không quản lý đĩa. Grafana là ngoại lệ có chủ đích: chạy trên máy cá nhân để tiết kiệm chi phí, không phải dịch vụ cloud. Khái niệm các mô hình dịch vụ được trình bày ở @sec:theory.

## Phạm vi và phân công {#sec:scope}

Phạm vi đồ án:

- Làm: KPI theo phút, đúng bốn luật ở @tbl:risks, cảnh báo qua Telegram, báo cáo lịch sử bốn trang, phân quyền theo sàn và miền, đo throughput, độ trễ, chi phí.
- Không làm: phát hiện boom hàng COD, luật thứ năm, huấn luyện mô hình học máy. Các luật dùng ngưỡng và hàm phát hiện bất thường có sẵn của Stream Analytics.

Nhóm có bốn thành viên. Mỗi người sở hữu một phần của pipeline và là người duyệt chính cho thư mục mã nguồn tương ứng (@tbl:team).

Table: Phân công công việc {#tbl:team widths=5,11}
| Thành viên | Phụ trách |
|---|---|
| Phạm Nguyễn Thanh Sơn (nhóm trưởng) | Kiến trúc, hạ tầng Terraform, CI/CD, phân quyền, chi phí, Grafana, Function cảnh báo, buổi chạy tổng và đo độ trễ theo region, ghép báo cáo |
| Trần Tuấn Minh | Chuẩn bị dữ liệu, producer và làm giàu dữ liệu, kịch bản gian lận, đo throughput, đánh giá precision và recall |
| Vũ Ngọc Bảo Thắng | Query Stream Analytics, bốn luật, xử lý event time, view silver và gold trên Synapse, tối ưu lưu trữ |
| Phạm Nguyễn Anh Tuấn | Power BI: dashboard real-time, báo cáo bốn trang, RLS, Power BI App, bố cục điện thoại |

# CƠ SỞ LÝ THUYẾT {#sec:theory}

## Điện toán đám mây và mô hình dịch vụ {#sec:theory-cloud}

NIST định nghĩa điện toán đám mây gồm năm đặc tính thiết yếu, ba mô hình dịch vụ và bốn mô hình triển khai [@nist800145]. Năm đặc tính là tự phục vụ theo nhu cầu, truy cập qua mạng, gộp tài nguyên, co giãn nhanh và dịch vụ được đo lường. Ba mô hình dịch vụ khác nhau ở chỗ người dùng còn phải tự quản lý phần nào:

- **IaaS**: nhà cung cấp lo máy và mạng; người dùng quản lý hệ điều hành, runtime và ứng dụng.
- **PaaS**: nhà cung cấp lo thêm hệ điều hành và runtime; người dùng chỉ cấu hình dịch vụ và viết ứng dụng.
- **SaaS**: người dùng dùng phần mềm hoàn chỉnh qua web.

**FaaS** là một dạng *serverless*: người dùng chỉ nộp hàm, nền tảng tự cấp tài nguyên khi có sự kiện và tính tiền theo lần chạy [@ms-func-plan]. Ở mọi mô hình, dữ liệu và danh tính vẫn là trách nhiệm của người dùng [@ms-shared-resp]; đây là lý do nhóm vẫn phải tự thiết kế phân quyền dù không quản lý máy chủ nào (@sec:security).

Đặc tính dịch vụ được đo lường quyết định cách nhóm vận hành. Mỗi dịch vụ trong đồ án tính tiền theo một đại lượng khác nhau: Event Hubs theo giờ tồn tại [@ms-eh-scale], Stream Analytics theo giờ có streaming unit, Synapse serverless theo dữ liệu quét, Functions theo lần chạy. Vì vậy cách tiết kiệm cũng khác nhau: hủy Event Hubs, dừng Stream Analytics, giảm dữ liệu quét (@sec:cost). Cách xếp từng thành phần vào mô hình dịch vụ nằm ở @sec:service-models.

## Định dạng lưu trữ {#sec:theory-storage}

Ba định dạng nhóm dùng khác nhau ở cách tổ chức dữ liệu (@tbl:formats-theory).

Table: So sánh ba định dạng dữ liệu {#tbl:formats-theory widths=2,4,4,4,4}
| Định dạng | Tổ chức | Ưu điểm | Nhược điểm | Nhóm dùng ở |
|---|---|---|---|---|
| JSON | Theo dòng, tự mô tả | Dễ đọc, có trường tùy chọn, lồng nhau | Lặp tên trường ở mỗi bản ghi, phải phân tích chuỗi khi đọc | Event gửi vào Event Hubs |
| CSV | Theo dòng, không schema | Gọn, tương thích rộng | Không mang kiểu dữ liệu, bên đọc phải biết trước cột | Dữ liệu tham chiếu giá, tỉnh |
| Parquet | Theo cột, có schema | Đọc đúng cột cần, nén tốt, có thống kê | Ghi nhiều file nhỏ thì kém hiệu quả | Data lake |

Một file Parquet chia dữ liệu thành các **row group**, mỗi row group chứa một **column chunk** cho từng cột, mỗi column chunk chia tiếp thành các **page** [@parquet-concepts]. Metadata nằm ở **footer** cuối file, được ghi sau dữ liệu để file có thể ghi trong một lượt [@parquet-docs]. Footer lưu thống kê cho từng column chunk [@parquet-pageindex], nên engine đọc footer trước để biết cần đọc cột nào, row group nào và bỏ qua phần còn lại. Dữ liệu cùng một cột có cùng kiểu và thường lặp giá trị (ví dụ cột `event_type` chỉ có ba giá trị), nên mã hóa từ điển, mã hóa độ dài chạy (RLE) và codec nén như Zstandard đạt tỷ lệ nén cao [@parquet-encodings; @parquet-compression]. Hiệu quả đo được của các tính chất này nằm ở @sec:storage.

![Parquet so với CSV, JSON trên dữ liệu cả tháng](figs/parquet-layout.png){#fig:parquet width=15}

@fig:parquet tóm tắt các tính chất này cùng số đo của nhóm. Thời gian đo trên cả tháng (67,501,979 dòng), trung vị 3 lần, laptop Intel Core i3-1220P với DuckDB 4 luồng; số CETAS là phép thử trên 1 giờ dữ liệu. Chi tiết ở @sec:storage.

**Data lake** là kho lưu file thô với chi phí thấp, đọc bằng nhiều engine khác nhau. Azure Data Lake Storage Gen2 là Blob Storage có bật *hierarchical namespace* (không gian tên phân cấp): đối tượng được tổ chức thành cây thư mục thật thay vì chỉ là tiền tố trong tên blob [@ms-adls]. Nhờ đó dữ liệu có thể phân vùng theo đường dẫn, ví dụ `raw_archive/yyyy/MM/dd/HH`. Khi truy vấn lọc theo giá trị của thư mục, engine chỉ mở file trong thư mục khớp; kỹ thuật này gọi là **partition pruning** (tỉa phân vùng). Synapse serverless làm được điều này qua hàm `filepath()` [@ms-synapse-bp].

Mỗi file tốn một lần mở và một lần đọc footer, nên nhiều file nhỏ làm truy vấn chậm hơn so với ít file lớn. Microsoft khuyến nghị file cho serverless SQL pool trong khoảng 100 MB đến 10 GB [@ms-synapse-bp]. Stream Analytics ghi file theo lô nhỏ, nên nhóm thử gộp file bằng CETAS, lệnh tạo bảng ngoài và ghi kết quả truy vấn ra storage [@ms-cetas].

Kiến trúc **medallion** chia dữ liệu trong lake thành ba lớp theo chất lượng: bronze là dữ liệu thô, silver đã kiểm tra và làm sạch, gold đã làm giàu và sẵn sàng cho báo cáo [@ms-medallion]. Nhóm áp dụng ba lớp này ở @sec:star.

## Xử lý luồng dữ liệu {#sec:theory-stream}

### Batch và stream

Xử lý theo lô (*batch*) chạy trên dữ liệu có giới hạn, đã thu thập xong, nên kết quả chỉ có sau khi lô kết thúc. Xử lý luồng (*stream*) chạy liên tục trên dữ liệu không có điểm kết thúc, cho kết quả ngay khi mỗi cửa sổ thời gian đóng. Với bài toán phát hiện sự cố trong vài phút, xử lý luồng phù hợp hơn.

Kiến trúc **Lambda** chạy song song một đường batch và một đường stream rồi ghép kết quả. Kiến trúc **Kappa** do Kreps đề xuất chỉ giữ đường xử lý luồng; muốn tính lại thì phát lại log [@kreps-kappa]. Hệ thống của nhóm gần với Kappa: mọi tính toán thời gian thực nằm trong một query Stream Analytics. Phần lịch sử không phải đường batch thứ hai tính lại cùng chỉ số, mà chỉ là view đọc lại event thô mà chính query đó ghi ra.

### Publish/subscribe và log phân vùng

Kafka và Event Hubs dùng cùng mô hình log phân vùng [@kafka-intro; @kafka-docs; @ms-eh-features]. Bên gửi ghi event vào một **topic** (event hub). Topic chia thành nhiều **partition**; mỗi partition là một log chỉ ghi nối thêm, mỗi event có một **offset** tăng dần. Event có cùng **partition key** luôn vào cùng partition, nên giữ đúng thứ tự theo khóa đó. Bên đọc thuộc các **consumer group**; mỗi group có vị trí đọc riêng, nên nhiều ứng dụng đọc cùng một luồng độc lập với nhau. Event Hubs hỗ trợ giao thức Kafka: client Kafka chỉ đổi cấu hình kết nối là gửi được lên Event Hubs [@ms-eh-kafka]. Nhóm dùng `user_id` làm partition key để giữ thứ tự event của từng người dùng cho luật bot, và phát triển với Kafka local trước khi chuyển lên cloud (@sec:etl).

### Thời gian trong xử lý luồng

Một event có ba mốc thời gian: **event time** là lúc sự kiện xảy ra, **ingestion time** là lúc hệ thống nhận (`EventEnqueuedUtcTime` của Event Hubs), **processing time** là lúc engine xử lý. Do mạng và thiết bị, event có thể đến trễ hoặc sai thứ tự. Nếu gom theo giờ đến, một event xảy ra cuối phút N mà đến ở phút N+1 sẽ bị tính sai phút mà không có lỗi nào báo ra.

Stream Analytics dùng `TIMESTAMP BY` để chọn event time; không khai báo thì xử lý theo giờ đến [@ms-asa-time]. Hai tham số điều khiển việc chờ: **late-arrival tolerance** (mặc định 5 giây) cho event đến trễ so với event time, và **out-of-order tolerance** (mặc định 0) cho event sai thứ tự. Event vượt quá mức chờ bị xử lý theo chính sách Adjust (đổi timestamp về mốc chấp nhận được) hoặc Drop (bỏ). Mức chờ càng lớn thì kết quả càng đúng nhưng càng ra chậm. Nhóm chọn 60/60 giây và Adjust để tính đúng event trễ 50 giây; cái giá về thời gian được phân tích ở @sec:latency.

![Event time và event đến trễ](figs/event-time.png){#fig:event-time width=15}

@fig:event-time minh họa event của phút N đến trễ sang phút N+1 và cách mức chờ 60 giây giữ nó ở đúng phút.

### Cửa sổ thời gian

Phép gom trên luồng phải gắn với một cửa sổ thời gian. Stream Analytics có năm loại cửa sổ, kết quả được xuất ở cuối mỗi cửa sổ [@ms-asa-windows]:

- **Tumbling**: các khoảng cố định liền nhau, không chồng lấn; mỗi event thuộc đúng một cửa sổ. Nhóm dùng cho KPI và luật 1, 3, 4.
- **Hopping**: các khoảng cố định nhảy theo một bước nhỏ hơn độ dài, nên chồng lấn; một event thuộc nhiều cửa sổ. Nhóm dùng cửa sổ 10 phút bước 1 phút cho luật 2.
- **Sliding**: chỉ xuất kết quả khi nội dung cửa sổ thay đổi, tức khi có event vào hoặc ra.
- **Session**: gom các event gần nhau, cửa sổ kéo dài tới khi im lặng quá một khoảng cho trước.
- **Snapshot**: gom các event có cùng timestamp.

Cửa sổ tumbling có điểm yếu là ranh giới cố định: một nhóm event trải qua ranh giới bị cắt làm đôi. Đây chính là lý do luật 2 bỏ sót ở lượt chạy đầu và luật 1 có rủi ro tương tự (@sec:eval).

### Join với dữ liệu tham chiếu

**Dữ liệu tham chiếu** (*reference data*) là bảng ít thay đổi, được Stream Analytics nạp vào bộ nhớ để join với luồng với độ trễ thấp; kích thước tối đa phụ thuộc số streaming unit [@ms-asa-refdata]. Nhóm dùng bảng giá tham chiếu 189,284 sản phẩm cho luật 3.

### Phát hiện bất thường trên chuỗi thời gian

`AnomalyDetection_SpikeAndDip` là hàm có sẵn của Stream Analytics, phát hiện điểm tăng vọt hoặc tụt bất thường trong một chuỗi giá trị. Mô hình bên dưới dùng thuật toán ước lượng mật độ nhân thích nghi (*adaptive kernel density estimation*) [@ms-asa-anomaly]. Hàm nhận ba tham số: độ tin cậy (càng cao càng ít cảnh báo), số điểm lịch sử dùng để học, và chế độ (`spikes`, `dips` hoặc cả hai). Kết quả trả về gồm điểm bất thường và cờ `IsAnomaly`. Khi cửa sổ chưa đủ số điểm, Stream Analytics tự điền giá trị thiếu [@ms-asa-anomaly-overview], nên điểm số lúc mới chạy kém tin cậy. Tài liệu không ghi số điểm tối thiểu; nhóm tự chọn chặn cảnh báo trong 10 phút đầu bằng `LAG` (@sec:rules).

### Ngữ nghĩa giao nhận

Stream Analytics bảo đảm giao output ít nhất một lần (**at-least-once**) [@ms-asa-output], tức một bản ghi có thể được ghi hai lần khi job thử lại. Khi output lỗi, chính sách mặc định là thử lại cho tới khi thành công [@ms-asa-errpolicy]. Hệ quả cho thiết kế: lớp silver loại trùng theo `event_id`, và Function chặn lặp cảnh báo theo khóa luật và đối tượng (@sec:alert-flow).

## Mô hình dữ liệu chiều {#sec:theory-dim}

Hệ thống giao dịch (**OLTP**) được thiết kế cho nhiều thao tác ghi nhỏ, dữ liệu chuẩn hóa để tránh lặp. Hệ thống phân tích (**OLAP**) được thiết kế cho truy vấn đọc lớn, gom và lọc theo nhiều chiều. Event phẳng của nhóm không thuộc hẳn loại nào: mỗi dòng lặp lại thuộc tính sản phẩm và thiếu thông tin như tên tỉnh, miền. Báo cáo đọc thẳng bảng phẳng vẫn chạy được, nhưng khó lọc theo phân cấp và không có chỗ gắn phân quyền theo miền.

Mô hình chiều của Kimball tổ chức dữ liệu phân tích thành hai loại bảng [@kimball-dwt]:

- Bảng **fact** ghi các sự kiện đo được. Mỗi bảng fact có một **grain**, tức định nghĩa chính xác một dòng là gì. Số đo cộng được qua mọi chiều (*additive*), như doanh thu, là loại dễ dùng nhất.
- Bảng **dimension** chứa ngữ cảnh của sự kiện: ai, cái gì, ở đâu, khi nào, bằng cách nào. Đây là các cột để lọc và nhóm trong báo cáo.

**Star schema** đặt bảng fact ở giữa, mỗi dimension là một bảng nối trực tiếp với fact. **Snowflake schema** chuẩn hóa tiếp dimension thành nhiều bảng theo phân cấp, ví dụ sản phẩm, danh mục cấp 2, danh mục cấp 1. Star ít phép nối hơn và là mô hình Power BI khuyến nghị: Power BI yêu cầu người dựng mô hình phân loại mỗi bảng là fact hoặc dimension, bộ lọc đi từ dimension xuống fact [@ms-pbi-star].

Khóa của dimension có hai cách chọn. **Khóa tự nhiên** là mã có sẵn trong nghiệp vụ (mã sản phẩm, mã tỉnh). **Khóa thay thế** (*surrogate key*) là số nguyên do kho dữ liệu tự sinh, tách khỏi mã nghiệp vụ, cần thiết khi phải giữ lịch sử thay đổi hoặc gộp nhiều nguồn có mã trùng. Khi thuộc tính của dimension thay đổi, **slowly changing dimension** type 1 ghi đè giá trị cũ, còn type 2 thêm dòng mới để giữ lịch sử. Các lựa chọn cụ thể của nhóm và lý do nằm ở @sec:flat-star.

## Đánh giá bộ phát hiện {#sec:theory-eval}

Một luật phát hiện được đánh giá bằng **ma trận nhầm lẫn**: đúng là gian lận và bị báo (TP), không phải gian lận nhưng bị báo (FP), là gian lận nhưng bị bỏ sót (FN). Từ đó:

- **Precision** = TP / (TP + FP): trong các cảnh báo, bao nhiêu phần đúng. Precision thấp làm đội trực mất thời gian với báo nhầm.
- **Recall** = TP / (TP + FN): trong các ca gian lận, bắt được bao nhiêu phần. Recall thấp nghĩa là có thiệt hại không ai biết.

Ví dụ ở lượt chạy đầu, luật 2 báo một thiết bị đúng và không báo nhầm, nhưng bỏ sót thiết bị thứ hai: precision 1/1 = 100%, recall 1/2 = 50%.

Muốn tính hai chỉ số này phải có **ground truth** (nhãn đúng). Dữ liệu thật không có nhãn gian lận, nên nhóm tự chèn gian lận và gắn nhãn `is_fraud`, `scenario` lên chính event được chèn. Nhãn chỉ dùng khi chấm điểm, luật không được đọc nhãn; nếu luật dùng nhãn thì kết quả 100% không còn ý nghĩa. Với sự cố thanh toán, kịch bản bỏ bớt event chứ không thêm, nên nhãn là một khoảng thời gian ghi trong file riêng.

Đơn vị chấm khác nhau theo luật vì mỗi luật báo trên một loại đối tượng: luật 1 chấm theo người dùng, luật 2 theo thiết bị, luật 3 theo sản phẩm, luật 4 theo khoảng thời gian sự cố. Một đối tượng có thể sinh nhiều dòng cảnh báo (luật 2 dùng cửa sổ hopping), nhưng chỉ tính một lần. Kết quả nằm ở @sec:eval.

## Các dịch vụ cloud sử dụng {#sec:theory-services}

@tbl:svc-detail tóm tắt từng dịch vụ: khái niệm chính, giới hạn và giá liên quan, cấu hình nhóm chọn. Giá lấy từ Azure Retail Prices API cho region japaneast, tra ngày 04/12/2026 [@ms-retail-prices].

Table: Các dịch vụ cloud, giới hạn và cấu hình của nhóm {#tbl:svc-detail widths=3,6,5,5}
| Dịch vụ | Khái niệm chính | Giới hạn, giá | Nhóm chọn |
|---|---|---|---|
| Event Hubs | Namespace chứa các event hub; partition, consumer group, SAS policy; endpoint Kafka [@ms-eh-features; @ms-eh-kafka] | 1 TU: vào 1 MB/s hoặc 1,000 event/s, ra 2 MB/s hoặc 4,096 event/s [@ms-eh-scale]; tối đa 32 partition và 20 consumer group ở Standard [@ms-eh-quotas]; 0.03 USD/TU-giờ, 0.028 USD mỗi triệu event [@ms-eh-pricing; @ms-retail-prices] | Standard 1 TU, 4 partition, 1 consumer group cho Stream Analytics, hai policy chỉ gửi và chỉ nghe |
| Stream Analytics | Job gồm input, query SQL, output; `TIMESTAMP BY`; reference input; managed identity | Tính theo giờ, theo số SU tối đa trong giờ; 0.4344 USD/SU-giờ [@ms-asa-pricing] | StandardV2, 1/3 SU (khoảng 0.145 USD/giờ), một query bảy output |
| ADLS Gen2 | Storage account, container, hierarchical namespace [@ms-adls] | Tính theo dung lượng và số thao tác đọc, ghi | Container `reference`, `lake`, `synapse` |
| Synapse serverless SQL pool | Truy vấn file trong lake bằng T-SQL, `OPENROWSET`, view, CETAS [@ms-synapse-serverless] | Chỉ tính theo dữ liệu xử lý: 6 USD/TB | Chỉ serverless; không tạo dedicated pool |
| Azure SQL Database | Free offer, serverless, tự tạm dừng; chỉ đăng nhập Entra | 100,000 vCore-giây, 32 GB dữ liệu mỗi tháng; tự tạm dừng sau 15 phút không dùng [@ms-sql-free] | Bảng KPI, cảnh báo, độ trễ |
| Azure Functions | Hàm chạy theo trigger HTTP; gói Consumption | Miễn phí 1,000,000 lần chạy và 400,000 GB-giây mỗi tháng; Linux Consumption là gói cũ, ngừng ngày 30/09/2028, Microsoft khuyến nghị Flex Consumption [@ms-func-plan] | Linux Consumption, Python 3.12, một hàm gửi Telegram |
| Power BI service | Semantic model, report, dashboard, streaming dataset, workspace, App [@ms-pbi-app], RLS [@ms-pbi-rls], mobile layout [@ms-pbi-mobile] | Streaming dataset ngừng tạo mới từ 31/10/2027 [@ms-pbi-streaming]; Pro dùng thử | Workspace chung, App cho người xem, 6 vai trò RLS |
| Entra ID, RBAC, managed identity | Danh tính, vai trò theo phạm vi; managed identity bỏ việc quản lý secret [@ms-entra-mi] | | SQL và Synapse chỉ đăng nhập Entra; Stream Analytics ghi SQL bằng managed identity |
| Cost Management, Budget | Phân tích chi phí theo dịch vụ, ngày; cảnh báo ngân sách | Dữ liệu trễ tới 72 giờ với gói trả theo mức dùng [@ms-cost-mgmt] | Budget 30 USD/tháng, cảnh báo 50/80/100% |
| Terraform | Hạ tầng dạng code khai báo; state ánh xạ tài nguyên thật với cấu hình; plan, apply [@tf-docs] | | Provider azurerm và azapi; state trên Blob |
| GitHub Actions và OIDC | Workflow nhận token ngắn hạn từ Entra qua federated credential, không lưu secret [@gh-oidc-azure] | | Hai workflow: CI và Terraform |
| Grafana, Telegram Bot API | Dashboard và alert rule [@grafana-docs]; bot gửi tin qua HTTPS | Bot gửi tối đa 20 tin mỗi phút vào một nhóm [@telegram-faq] | Grafana chạy local, một alert độ trễ; bot chung cho Function và Grafana |

Hai dịch vụ cần ghi chú thêm. Event Hubs tính TU theo giờ, tối thiểu một giờ, và chỉ chiều vào bị giới hạn khi vượt TU [@ms-eh-scale]. Với Stream Analytics, tài liệu chỉ nêu cách tính theo giờ và số SU; việc chi phí chỉ phát sinh khi job chạy là quan sát của nhóm trên hóa đơn (@sec:cost).

# THIẾT KẾ HỆ THỐNG VÀ MÔ HÌNH DỮ LIỆU {#sec:design}

## Kiến trúc tổng thể {#sec:arch}

![Kiến trúc tổng thể của hệ thống](figs/architecture-report.png){#fig:arch width=14}

@fig:arch là kiến trúc tổng thể. Khung xanh là resource group trên Azure (region Japan East); khung nét đứt là máy của thành viên chạy producer; khung vàng là workspace Power BI. Số trong vòng tròn là thứ tự luồng dữ liệu (nét liền), chữ A đến E là các mối điều khiển (nét đứt tím). Màu nét phân biệt ba nhánh dữ liệu, bước chuẩn bị dữ liệu (xám) và điều khiển (tím).

Bước chuẩn bị (xám):

- (1) Bộ REES46 tải từ Kaggle một lần, loại trùng và chuyển sang Parquet trên máy; đây không phải luồng dữ liệu từ Kaggle.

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
- (13) Power BI đọc lớp gold cho báo cáo lịch sử; báo cáo phát hành qua Power BI App cho giám đốc và quản lý sàn, miền, có phân quyền theo dòng.

Hình còn hai mũi tên không đánh số: báo cáo lịch sử đọc thêm bảng `dbo.alerts` trong Azure SQL cho trang cảnh báo, và Synapse đọc file tỉnh trong dữ liệu tham chiếu để dựng `dim_province`.

Lớp điều khiển gồm năm mối. Mọi thứ là mã trong GitHub (A). GitHub Actions chạy kiểm tra và Terraform (B). Terraform dựng các tài nguyên trong resource group (C). Entra ID quản lý đăng nhập: Azure SQL và Synapse chỉ nhận tài khoản Entra (D). GitHub Actions đăng nhập Azure qua Entra bằng OIDC, không có secret (E).

## Data contract {#sec:contract}

Data contract là thỏa thuận về hình dạng dữ liệu giữa các phần do các thành viên khác nhau viết: producer sinh đúng định dạng, Stream Analytics đọc và ghi đúng định dạng, dashboard đọc đúng cột. Mọi thay đổi trường phải sửa tài liệu contract trước rồi mới sửa mã. @tbl:contract liệt kê các trường chính của một event.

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

- Có ba mốc thời gian khác nhau. `event_time` là giờ nghiệp vụ, khi chạy live bằng giờ hiện tại để Stream Analytics so với lúc event đến. `sent_time` là lúc producer gửi. `EventEnqueuedUtcTime` là lúc Event Hubs nhận, do Event Hubs gắn vào chứ không nằm trong payload.
- Số đơn là số `order_id` khác nhau; GMV là tổng `price_vnd` của các event `purchase`.
- Luôn gửi đủ trường; trường không áp dụng thì để `null`.
- Partition key là `user_id`, nên event của cùng một người dùng nằm chung một partition và giữ đúng thứ tự.
- Gian lận `payment_outage` không có event mang nhãn: kịch bản bỏ bớt purchase thật, nên nhãn của nó là một khoảng thời gian ghi trong file ground truth.

Dữ liệu tham chiếu gồm hai file CSV nạp vào Stream Analytics và Synapse. `price_list.csv` có giá tham chiếu của 189,284 sản phẩm, tính bằng trung vị giá dương của mỗi sản phẩm trong cả tháng; đây là giá ước tính, không phải giá niêm yết. `provinces.csv` có 34 tỉnh thành với tên, miền (`bac`, `trung`, `nam`) và dân số.

## Luồng ETL tự động {#sec:etl}

Khi pipeline chạy, không có bước nào phải làm tay giữa các khâu. Luồng gồm bốn bước:

1. Extract: producer đọc file Parquet đã loại trùng, làm giàu từng dòng, chèn kịch bản và phát lại theo nhịp gốc nhân hệ số `--speed`. Event gửi lên Event Hubs bằng giao thức Kafka qua TLS.
2. Transform: một query Stream Analytics đọc input một lần trong biểu thức `WITH`, rồi tách ra các nhánh tính KPI, bốn luật và độ trễ. Đọc một lần là bắt buộc vì theo quan sát của nhóm, mỗi `FROM` mở một receiver riêng, mà mỗi partition chỉ cho tối đa 5 receiver đồng thời (loại non-epoch) trong một consumer group [@ms-eh-quotas].
3. Load: cùng một query ghi ra bảy đầu ra (@tbl:outputs).
4. Phục vụ lịch sử: view silver và gold trên Synapse serverless đọc thẳng file Parquet trong lake; các view được triển khai bằng script từ Git.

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

Job có một input Event Hubs, hai input tham chiếu và bảy output. Event thô được ghi thẳng vào lake, không chờ cửa sổ, theo lô tối đa 2,000 dòng hoặc 1 phút. KPI và cảnh báo phải chờ cửa sổ một phút đóng, cộng thêm thời gian chờ event trễ 60 giây, nên ra chậm hơn event thô (giải thích ở @sec:latency).

![Producer đang phát event lên Event Hubs](../slides/img/crop/producer-terminal.png){#fig:producer width=7}

@fig:producer là màn hình producer trong một lượt chạy: mỗi dòng báo số event đã gửi, tốc độ và mức trễ so với lịch phát lại.

## Thiết kế bốn luật {#sec:rules}

Cả bốn luật dùng kỹ thuật có sẵn của Stream Analytics, nhóm không tự viết thuật toán. Ngưỡng của luật 1 và 3 được chọn sau khi đo hành vi thật trong cả tháng (@tbl:rules).

Table: Thiết kế bốn luật {#tbl:rules widths=3,5,4,5}
| Luật | Kỹ thuật | Điều kiện báo | Căn cứ từ dữ liệu thật |
|---|---|---|---|
| 1. Bot | Đếm đơn khác nhau theo người dùng, tumbling 1 phút | > 10 đơn | Người dùng thật tối đa 3 đơn khác nhau mỗi phút |
| 2. Săn voucher | Đếm tài khoản mới theo thiết bị và voucher, hopping 10 phút bước 1 phút | > 3 tài khoản | Mỗi người dùng thật có thiết bị riêng (giả định giả lập) |
| 3. Sai giá | JOIN bảng giá tham chiếu, tumbling 1 phút theo sản phẩm | Giá trung bình thấp hơn tham chiếu quá 50% | Giá một sản phẩm dao động tới 1.67 lần ở p99 |
| 4. Sự cố thanh toán | Số đơn mỗi phút vào `AnomalyDetection_SpikeAndDip`, chế độ `dips` | Mô hình báo bất thường, độ tin cậy 80 | Hai sự cố thật về 0 đơn |

Luật 2 dùng cửa sổ hopping vì lượt chạy đầu với cửa sổ tumbling 10 phút đã bỏ lọt một thiết bị: 6 tài khoản bị ranh giới cửa sổ cắt thành 3 cộng 3, không nhóm nào vượt ngưỡng. Luật 3 chỉ báo giá thấp, vì giá cao hơn tham chiếu không làm cửa hàng lỗ. Luật 4 cần một điểm cho mọi phút có lưu lượng, kể cả phút có lượt xem mà không có đơn (giá trị 0); nếu bỏ các phút đó, đoạn mất đơn sẽ biến khỏi chuỗi đầu vào. Luật 4 cũng chặn cảnh báo trong 10 phút đầu để mô hình có đủ lịch sử. Trích đoạn luật 1:

```sql
SELECT System.Timestamp() AS alert_time, 'bot' AS rule_name,
       CAST(user_id AS nvarchar(max)) AS entity_id,
       CAST(COUNT(DISTINCT order_id) AS float) AS metric_value
FROM ev
WHERE event_type = 'purchase'
GROUP BY user_id, TUMBLINGWINDOW(minute, 1)
HAVING COUNT(DISTINCT order_id) > 10
```

Bốn luật cùng trả về một cấu trúc 8 cột (thời điểm, tên luật, loại và mã đối tượng, chỉ số, giá trị, ngưỡng, mã event), được gộp bằng `UNION` rồi ghi ra Azure SQL và Functions. Kết quả đánh giá nằm ở @sec:eval.

## Mô hình dữ liệu trên data lake {#sec:star}

### Ba lớp bronze, silver, gold

Dữ liệu lịch sử đi qua ba lớp theo kiến trúc medallion [@ms-medallion] (@tbl:layers). Chỉ lớp bronze là file thật; silver và gold là view trên Synapse serverless, không sao chép dữ liệu. @fig:medallion là đường đi của dữ liệu qua ba lớp tới Power BI.

![Ba lớp bronze, silver, gold](figs/medallion.png){#fig:medallion width=15}

Table: Ba lớp dữ liệu trên data lake {#tbl:layers widths=2,5,3,6}
| Lớp | Nằm ở đâu | Dạng | Việc làm ở lớp này |
|---|---|---|---|
| Bronze | Container `lake`, thư mục `raw_archive/yyyy/MM/dd/HH` | File Parquet do Stream Analytics ghi | Giữ nguyên event và thời điểm Event Hubs nhận |
| Silver | `silver.events_raw`, `silver.events` | View | Ép kiểu, lấy năm, tháng, ngày, giờ từ đường dẫn thành cột; bỏ dòng thiếu khóa; loại trùng theo `event_id` |
| Gold | Schema `gold` | View | Star schema: `fact_events` và 5 dimension cho Power BI |

`silver.events_raw` dùng hàm `filepath()` để biến các cấp thư mục thành cột phân vùng. Khi truy vấn lọc theo các cột này, Synapse chỉ mở file của phân vùng cần đọc. `silver.events` loại trùng bằng `ROW_NUMBER` theo `event_id`, giữ bản Event Hubs nhận sau cùng. Vì hàm cửa sổ này cần thấy mọi dòng, truy vấn trên `silver.events` không còn tỉa được phân vùng. Các view gold đọc `silver.events` trên toàn bộ lịch sử nên cũng không tỉa phân vùng; chỉ các truy vấn đo theo từng lượt chạy mới lọc phân vùng trên `silver.events_raw` trước rồi mới loại trùng.

### Từ bảng phẳng sang star schema {#sec:flat-star}

Phần này trình bày cách nhóm đi từ event phẳng tới star schema, theo bảy bước.

Bước 1, điểm xuất phát. Mỗi event trong silver là một dòng phẳng chứa sẵn mọi thuộc tính. Ba dòng mẫu dưới đây (rút gọn cột) cho thấy hai vấn đề. Thuộc tính của sản phẩm `1004856` lặp lại ở mọi dòng của sản phẩm đó. Event chỉ có mã tỉnh `HCM`, không có tên tỉnh, miền hay dân số, trong khi báo cáo và phân quyền cần miền.

Table: Ba event phẳng của cùng một sản phẩm {#tbl:flat widths=3,9,3,3,2,3}
| Loại | Danh mục | Thương hiệu | Sàn | Mã tỉnh | Thanh toán |
|---|---|---|---|---|---|
| view | electronics.smartphone | samsung | shopee | HCM | `null` |
| cart | electronics.smartphone | samsung | shopee | HCM | `null` |
| purchase | electronics.smartphone | samsung | shopee | HCM | momo |

Bước 2, chọn grain. Grain là định nghĩa một dòng của bảng fact [@kimball-dwt]. Nhóm chọn một dòng fact bằng một event sau khi loại trùng. Không gộp sẵn theo đơn vì báo cáo cần cả phễu view, cart, purchase và tỷ lệ chuyển đổi theo phiên; gộp theo đơn sẽ mất các event xem và thêm giỏ.

Bước 3, xác định dimension từ câu hỏi báo cáo. Mỗi dimension trả lời một câu hỏi mà bốn trang báo cáo đặt ra: khi nào (ngày, giờ), sản phẩm gì (danh mục, thương hiệu), bán trên sàn nào, ở tỉnh và miền nào, trả bằng gì. Câu hỏi nào báo cáo không đặt ra thì không tạo dimension, ví dụ không có dimension thiết bị hay voucher.

Bước 4, tách từng dimension. @tbl:dims tóm tắt cách tạo từng view, lấy theo mã SQL của lớp gold.

Table: Cách tạo năm dimension {#tbl:dims widths=3,3,3,7}
| Dimension | Tạo từ | Khóa | Cách làm |
|---|---|---|---|
| `dim_date` | `event_time` của silver | `date_key` = `yyyyMMddHH` (số nguyên) | `DISTINCT` theo giờ, thêm ngày, năm, quý, tháng, thứ, giờ UTC |
| `dim_product` | silver | `product_id` | Mỗi sản phẩm lấy dòng Event Hubs nhận sau cùng (`ROW_NUMBER`); tách `category_code` theo dấu chấm thành 3 cấp danh mục |
| `dim_channel` | silver | tên sàn | `DISTINCT` |
| `dim_province` | file `provinces.csv` | mã tỉnh | Đọc thẳng file tham chiếu bằng `OPENROWSET`, thêm tên tỉnh, miền, dân số |
| `dim_payment` | silver, chỉ `purchase` | phương thức | `DISTINCT`, thiếu thì gán `(unknown)` |

Mỗi dimension có một quyết định riêng:

- `dim_date` có grain theo giờ chứ không theo ngày, vì đợt sale diễn biến theo giờ. Hạn chế: view chỉ sinh các giờ có event, không phải lịch đầy đủ.
- `dim_product` gộp cả ba cấp danh mục vào một bảng thay vì tách bảng danh mục riêng. Đây là lựa chọn star thay cho snowflake: ít phép nối, đúng mô hình Power BI khuyến nghị [@ms-pbi-star]. Giữ giá trị mới nhất của mỗi sản phẩm, ghi đè giá trị cũ, tương đương slowly changing dimension type 1.
- `dim_province` là dimension duy nhất mang thêm thông tin mà event không có: miền (dùng cho phân quyền) và dân số.
- `dim_payment` chỉ áp cho đơn mua; event xem và thêm giỏ có khóa thanh toán `NULL`.

![Tách một event phẳng thành fact và năm dimension](figs/flat-to-star.png){#fig:flat-star width=15}

@fig:flat-star cho thấy từng nhóm trường của một event mua hàng đi về dimension nào. Thứ tự trường trong JSON được xếp lại theo nhóm dimension cho dễ nhìn, giá trị giữ nguyên ví dụ ở @sec:contract. Mỗi màu là một dimension; chữ xám là các trường không đưa vào gold (`schema_version`, thiết bị, `is_new_account`, voucher, các mốc thời gian phụ). Các trường còn lại đi thẳng vào `fact_events`.

Bước 5, bảng fact giữ lại gì. `fact_events` giữ khóa tới năm dimension, số đo `price_vnd`, các cờ `is_fraud`, `is_late`, `scenario`, và các thuộc tính ở mức event như `event_type`, `user_id`, `session_id`, `order_id`. Khóa ngày được tính lại từ `event_time` bằng đúng công thức của `dim_date`. Các thuộc tính mô tả như danh mục, thương hiệu, tên tỉnh đã chuyển sang dimension và không còn lặp lại trong fact. Hai chỉ số chính được tính trên fact: số đơn là `COUNT(DISTINCT order_id)` của purchase, GMV là tổng `price_vnd` của purchase.

Bước 6, các quyết định thiết kế và lý do:

- Dùng khóa tự nhiên (mã sản phẩm, tên sàn, mã tỉnh) thay cho khóa thay thế. Synapse serverless chỉ có view, không có chỗ lưu bảng ánh xạ khóa thay thế; khóa tự nhiên trong dữ liệu đã ổn định.
- Mọi lớp là view, không có bảng vật lý. Không tốn thêm lưu trữ và luôn khớp với lake; đổi lại mỗi lần đọc phải quét file Parquet và tính tiền theo dữ liệu quét (@sec:storage).
- Không có `fact_alerts`. Cảnh báo nằm ở Azure SQL, Synapse không đọc được qua nguồn dữ liệu của lake; Power BI đọc thẳng bảng `dbo.alerts`.
- Kiểm tra sau khi dựng (21/11/2026): `fact_events` và `silver.events` cùng 193,807 dòng, `dim_province` đủ 34 dòng, không có sản phẩm nào trong fact thiếu dòng ở `dim_product`.

Bước 7, Power BI dùng mô hình. Mỗi dimension nối với fact theo quan hệ một nhiều, lọc một chiều từ dimension xuống fact. Phân quyền theo dòng đặt bộ lọc trên `dim_channel` và `dim_province`; bộ lọc tự lan xuống `fact_events` nên mọi trang dùng fact đều bị giới hạn theo sàn hoặc miền (@sec:rls). @fig:star-erd là sơ đồ star schema cuối cùng: fact ở giữa, năm dimension xung quanh. Hình chỉ vẽ cột chính của `dim_date`; view còn các cột năm, quý, tháng, ngày trong tháng và thứ trong tuần. Quan hệ với `dim_date`, `dim_product`, `dim_channel` và `dim_province` là bắt buộc; chỉ quan hệ với `dim_payment` là tùy chọn vì `payment_key` bằng `NULL` ở event xem và thêm giỏ. Hình không vẽ bốn cột phân vùng của fact và cột `day_of_month` của `dim_date`.

![Star schema của lớp gold](figs/star-erd.png){#fig:star-erd width=15}

## Luồng cảnh báo {#sec:alert-flow}

Cảnh báo đi theo hai đường tách biệt. Cảnh báo của bốn luật đi từ Stream Analytics sang Azure Functions rồi tới Telegram. Grafana chỉ gửi một loại cảnh báo: độ trễ pipeline vượt 5,000 ms kéo dài 1 phút. Grafana vẫn hiện panel từ `dbo.alerts` nhưng không gửi Telegram cho bốn luật, để không trùng tin.

Function `fraud_alert` được thiết kế theo cách Stream Analytics gửi dữ liệu. Stream Analytics gửi theo lô qua HTTP, chờ mã 200 và gửi lại nếu quá thời gian; đôi khi gửi lô rỗng để kiểm tra kết nối. Vì vậy Function:

- gộp cả lô thành một tin Telegram, vì bot chỉ được gửi tối đa 20 tin mỗi phút vào một nhóm [@telegram-faq];
- chặn lặp 10 phút theo khóa luật và đối tượng, vì luật 2 dùng cửa sổ hopping nên một thiết bị sinh khoảng 10 dòng cảnh báo;
- luôn trả 200 nhanh và chấp nhận lô rỗng.

Mỗi tin có số cảnh báo, giờ, tên luật, đối tượng, giá trị đo và ngưỡng (@fig:telegram ở @sec:eval). Với luật 4, ngưỡng 90 trong tin chỉ là số hiển thị; điều kiện báo là `IsAnomaly = 1` do mô hình trả về.

## Bảo mật và phân quyền {#sec:security}

Nhóm áp dụng bốn nguyên tắc: quyền tối thiểu, không dùng mật khẩu SQL, ưu tiên danh tính được quản lý thay cho secret, và secret chỉ nằm trong file `.env` không đưa lên Git hoặc trong app settings. @tbl:iam tóm tắt ai có quyền gì.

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

![Role assignment trên resource group ](../slides/img/crop/iam-rg.png){#fig:iam-rg width=12}

@fig:iam-rg là danh sách role assignment trên resource group chung. Azure SQL và Synapse chỉ cho đăng nhập bằng Entra ID; Stream Analytics ghi vào SQL bằng managed identity nên không có mật khẩu nào trong cấu hình job. Có hai ngoại lệ có chủ đích. Grafana chạy trên máy cá nhân nên không dùng được managed identity, phải dùng app Entra có client secret hạn tới 31/12/2026. Firewall của SQL và Synapse mở mọi IP vì IP nhà của thành viên thay đổi, bù lại chỉ nhận đăng nhập Entra. Nhóm cũng ghi nhận các chỗ còn dùng khóa: producer và Stream Analytics vào Event Hubs bằng SAS policy, Stream Analytics ghi Storage bằng account key.

## Hạ tầng dạng code và CI/CD {#sec:iac}

Phần lớn tài nguyên trong resource group được khai báo bằng Terraform. Các ngoại lệ: resource group và các role Azure cấp tay, hai namespace tạm dùng đo độ trễ theo region, một app setting của Function đặt tay, và mã Function được deploy bằng file zip ngoài CI. State Terraform nằm trên một Blob riêng có versioning và khóa chống xóa. Query Stream Analytics, view SQL, dashboard Grafana và báo cáo Power BI (định dạng PBIP) cũng nằm trong Git; thay đổi mã và hạ tầng đi qua pull request có check bắt buộc.

Quy trình CI/CD:

1. Mọi pull request phải qua hai check bắt buộc: `lint-test` (ruff, pytest) và `tf-validate` (định dạng và kiểm tra Terraform).
2. Pull request sửa hạ tầng hoặc query còn chạy `terraform plan` và báo đỏ nếu plan có hủy hoặc tạo lại tài nguyên. Check này bắt được các trường hợp Azure tự điền thuộc tính khiến Terraform muốn tạo lại tài nguyên.
3. Sau khi merge, thành viên chạy tay workflow với một trong bốn lệnh: `plan`, `apply`, `destroy-eventhubs`, `destroy`.
4. GitHub Actions đăng nhập Azure bằng OIDC: workflow nhận token ngắn hạn từ Entra ID qua federated credential, app CI không có client secret [@gh-oidc-azure].

Lệnh `destroy-eventhubs` tồn tại vì Event Hubs tính tiền theo giờ tồn tại [@ms-retail-prices]: mỗi buổi test kết thúc bằng việc hủy riêng Event Hubs, còn các tài nguyên không tốn tiền khi rảnh được giữ lại (@sec:cost).

# HIỆN THỰC VÀ KẾT QUẢ {#sec:results}

## Dựng và vận hành môi trường {#sec:ops}

Vì Event Hubs tính tiền theo giờ tồn tại [@ms-eh-scale] và Stream Analytics chỉ phát sinh chi phí trong giờ chạy (theo quan sát hóa đơn của nhóm), nhóm không để hệ thống chạy thường trực. Mỗi buổi test đi theo một trình tự cố định:

1. Chạy workflow `apply` trên GitHub Actions để dựng lại Event Hubs và cập nhật query.
2. Mỗi thành viên chạy script lấy khóa gửi mới vào file `.env`, vì khóa đổi mỗi lần Event Hubs được dựng lại.
3. Kiểm tra quyền ghi SQL của Stream Analytics, rồi start job.
4. Chạy producer với kịch bản cần test.
5. Stop job Stream Analytics trước, rồi chạy workflow `destroy-eventhubs`.
6. Kiểm tra ba điều: không còn namespace Event Hubs, job ở trạng thái Stopped, service Grafana đã dừng.

@tbl:config là các cấu hình chính và lý do chọn.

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

Một số lỗi đã gặp khi dựng và cách xử lý:

- `terraform plan` xanh nhưng `apply` lỗi. API Azure chỉ kiểm giá trị lúc tạo: số streaming unit của StandardV2 phải nhập theo đơn vị nhân 10 (tối thiểu 3), output Parquet bắt buộc hai tham số gom lô. Từ đó, mọi thay đổi hạ tầng được nhóm trưởng chạy thử trọn quy trình từ máy trước khi giao thành viên.
- Một output lỗi làm kẹt mọi output. Với chính sách lỗi mặc định, khi một output (ví dụ SQL chưa có user cho identity của job) ghi thất bại, cả job dừng ghi và thử lại khoảng 30 giây một lần. Event không mất, nhưng số đo độ trễ của đợt đó vô nghĩa. Bước kiểm tra quyền SQL vì vậy được đặt trước bước start job.
- Hàm `MIN`, `MAX` trên chuỗi qua được bước biên dịch query nhưng lỗi lúc job chạy. Cột `event_id` của cảnh báo vì vậy luôn để `NULL`.
- Function mất mã sau khi đổi khóa storage: Terraform chỉ cập nhật một trong hai app setting chứa chuỗi kết nối, setting còn lại phải đặt tay rồi khởi động lại app.

## Tốc độ đọc và ghi {#sec:throughput}

Nhóm đo tốc độ ghi với hai đích, mỗi phép đo lặp 3 lần (@tbl:throughput). Với Kafka chạy local, producer gửi 200,000 event ở mức đặt rất cao, mỗi lần khoảng 5.3 giây, để biết mức trần của chính producer. Với Event Hubs 1 TU, mỗi mức tốc độ chạy khoảng 60 giây để biết giới hạn của cloud. Tốc độ là số event đích đã xác nhận chia cho thời gian chạy.

Table: Tốc độ ghi và đọc đo được {#tbl:throughput widths=4,6,6}
| Chiều | Kafka local | Event Hubs Standard 1 TU |
|---|---|---|
| Ghi | khoảng 37,500 event/s (mức trần của producer một luồng) | nhận kịp hoàn toàn 1,000 event/s; ổn định khoảng 1,500 event/s; vượt ngắn hạn 2,266 event/s trong khoảng 1 phút |
| Đọc | khoảng 700,000 event/s (khoảng 430 MB/s); 1.0 đến 2.1 triệu event/s khi dữ liệu còn trong cache | chưa đo |

Ba nhận xét rút ra:

- Producer không phải nút thắt: trên máy đo, nó gửi nhanh gấp khoảng 25 lần mức Event Hubs nhận.
- Mức dừng khoảng 1,500 event/s khớp với giới hạn dung lượng 1 MB/s của 1 TU hơn là giới hạn 1,000 event/s [@ms-eh-scale]: event của nhóm khoảng 637 byte, nên 1 MB/s tương ứng khoảng 1,570 event/s. Đây là suy luận từ số đo. Gửi theo lô lớn hơn cũng không nâng được mức ổn định.
- Metric `ThrottledRequests` luôn bằng 0 dù đã chạm trần. Với client Kafka, dấu hiệu bị giới hạn là tốc độ không tăng và producer trễ lịch ngày càng nhiều.

Đọc nhanh hơn ghi hàng chục lần vì consumer lấy message theo lô lớn và không chờ broker xác nhận. Ở phía cloud, phép đo gần nhất là truy vấn tổng hợp trên Synapse serverless: quét 330 MB trong 86.6 giây (@sec:laptop-cloud); đây là thời gian một truy vấn, không phải tốc độ đọc thuần. Tốc độ đọc từ Event Hubs chưa đo được trong thời gian đồ án; theo tài liệu, 1 TU cho đọc ra tối đa 2 MB/s hoặc 4,096 event/s [@ms-eh-scale].

Từ các số này, nhóm giới hạn hệ số phát lại `--speed` ở mức 4: đỉnh gốc 243 event/s nhân 4 là khoảng 970 event/s, dưới mức Event Hubs nhận kịp hoàn toàn.

## Độ trễ {#sec:latency}

### Độ trễ trong pipeline

Nhóm đo độ trễ ở hai chặng riêng, vì đồng hồ máy producer và đồng hồ Azure lệch nhau:

- Producer tới Event Hubs: đo thời gian từ lúc gửi tới lúc nhận xác nhận (ack), trên cùng một đồng hồ của máy producer. Trung bình khoảng 118 đến 122 ms tới japaneast.
- Event Hubs tới Stream Analytics: hiệu của hai mốc đều do Azure gắn (`EventEnqueuedUtcTime` và `EventProcessedUtcTime`), lấy trung bình theo phút. Trong buổi chạy 22/11, trung vị các phút là 136 ms ở lượt A2 (23 phút, 113,928 event) và 128 ms ở lượt B (31 phút, 498,298 event).

Cộng hai chặng, độ trễ từ lúc gửi tới lúc Stream Analytics xử lý ước tính **khoảng 250 đến 260 ms**. Đây là phép cộng hai phép đo khác thời điểm, không phải đo trực tiếp. Nhóm không dùng cột độ trễ producer tới Event Hubs tính trong query, vì cột này so `sent_time` của máy producer với giờ Azure và cho ra số âm (trung bình từ −61 đến −91 ms) do lệch đồng hồ.

Có hai điểm bất thường chưa giải thích được. Ở lượt A2, phút ngay sau lúc start job có độ trễ 6,775 ms, các phút còn lại 125 đến 197 ms; khả năng do job vừa khởi động. Metric `InputEvents` của job lớn hơn số event đã gửi (1,135,421 so với 726,154, trong đó có 8,000 event rác từ lần đo region đầu tiên); phần chênh còn lại chưa rõ nguyên nhân.

Độ trễ xử lý khác với độ trễ người dùng thấy. KPI chỉ được ghi khi cửa sổ một phút đóng, mà cửa sổ phải chờ thêm 60 giây cho event trễ. Vì vậy số liệu hiện trên dashboard sau 1 đến 3 phút. Đây là đánh đổi có chủ đích để KPI tính theo giờ xảy ra: trong lượt kiểm tra 17/11 với 5% event trễ 50 giây (76,790 event, 3,803 event trễ), KPI trong SQL khớp với dữ liệu thô ở cả 16 trên 16 phút, tổng GMV hai bên cùng 13,943,590,057 VND, metric `DroppedOrAdjustedEvents` bằng 0.

![Metric của job Stream Analytics trên portal](figs/asa-metrics.png){#fig:asa-metrics width=12}

@fig:asa-metrics là metric của job trên portal trong một buổi chạy: số event vào và ra mỗi phút.

### Độ trễ theo region

Rubric yêu cầu đo độ trễ khi đặt dịch vụ ở các region khác nhau. Nhóm dựng thêm hai namespace Event Hubs tạm ở koreacentral và centralindia, gửi 2,000 event 600 byte ở 50 event/s từ cùng một máy ở Việt Nam, đo thời gian tới khi nhận ack. Mỗi region đo hai lần; hai namespace tạm được xóa ngay sau khi đo (@tbl:region).

Table: Độ trễ ack từ Việt Nam tới Event Hubs theo region (ms) {#tbl:region widths=4,2,2,2,2,2}
| Region | Lần | Trung bình | p50 | p95 | p99 |
|---|---:|---:|---:|---:|---:|
| japaneast | 1 | 117.9 | 94 | 141 | 844 |
| japaneast | 2 | 121.6 | 94 | 172 | 922 |
| koreacentral | 1 | 106.8 | 79 | 110 | 937 |
| koreacentral | 2 | 98.0 | 78 | 109 | 703 |
| centralindia | 1 | 126.4 | 94 | 188 | 1,062 |
| centralindia | 2 | 114.5 | 94 | 141 | 922 |

koreacentral thấp nhất ở cả hai lần, nhưng chênh lệch chỉ vài chục ms và mỗi region mới có hai lần đo, nên chưa đủ để kết luận chắc. p99 khoảng 0.7 đến 1.1 giây ở mọi region, nhiều khả năng do mở kết nối và các event đầu (phép đo chưa bỏ phần làm nóng). Giới hạn của phép đo: chỉ đo chặng producer tới Event Hubs; chặng qua Stream Analytics chỉ có ở japaneast vì job đặt ở đó. Cả 6 lần đo không có lỗi gửi.

## Tối ưu lưu trữ và tốc độ đọc {#sec:storage}

### So sánh định dạng

Nhóm tạo CSV nén gzip, JSON Lines nén gzip và Parquet Zstandard từ cùng một file Parquet nguồn, kiểm tra cả bốn cho cùng kết quả, rồi chạy cùng một truy vấn tổng hợp bằng DuckDB (4 luồng, Intel Core i3-1220P, trung vị 3 lần sau một lần làm nóng). Truy vấn đếm dòng, đếm phiên khác nhau, đếm purchase và tính tổng giá purchase (@tbl:formats).

Table: Dung lượng và thời gian đọc theo định dạng {#tbl:formats widths=6,3,3}
| Định dạng | Dung lượng | Thời gian |
|---|---:|---:|
| CSV gzip | 2.86 GB | 60.49 s |
| JSON Lines gzip | 3.30 GB | 58.57 s |
| Parquet Zstandard (chuyển đổi lại) | 1.19 GB | 31.63 s |
| Parquet nguồn | 1.19 GB | 11.83 s |

Parquet **nhỏ hơn CSV nén khoảng 58% và đọc nhanh hơn từ 1.9 lần (bản chuyển đổi lại) tới khoảng 5 lần (bản nguồn)**. Lý do được tóm tắt trong @fig:parquet: định dạng cột chỉ đọc đúng các cột cần, dữ liệu cùng kiểu nằm cạnh nhau nên nén tốt, và thống kê trong file cho phép bỏ qua phần không cần đọc (@sec:theory-storage). Hai file Parquet gần như cùng dung lượng nhưng thời gian chênh gần 3 lần; nhóm chưa đo nguyên nhân, khả năng do cách chia row group và cache hệ điều hành. Vì vậy nhóm không quy toàn bộ chênh lệch cho tên định dạng.

### Phân vùng và lọc trước khi loại trùng

Stream Analytics ghi event thô vào thư mục theo năm, tháng, ngày, giờ. Trên lake có 169,736 bản ghi, truy vấn đếm toàn bộ quét 47 MB; lọc đúng phân vùng giờ 09:00 ngày 15/11/2026 qua `silver.events_raw` trả 108,735 dòng và chỉ quét 16 MB. Trong phép so laptop với cloud ở @sec:laptop-cloud, Synapse quét 330 MB thay vì cả file 1.19 GB nhờ chỉ đọc 4 cột. Hai kỹ thuật này cộng lại quyết định chi phí của Synapse serverless, vốn tính tiền theo dữ liệu quét.

Do `silver.events` loại trùng bằng hàm cửa sổ, truy vấn trên view này không tỉa được phân vùng. Các view gold dựng trên `silver.events` nên mỗi lần đọc quét toàn bộ lịch sử; đây là hạn chế đã biết của thiết kế chỉ dùng view. Các truy vấn đo theo từng lượt chạy (như phép đếm trên) lọc phân vùng trên `silver.events_raw` trước rồi mới loại trùng.

### Gộp file nhỏ bằng CETAS

Stream Analytics ghi nhiều file nhỏ: phân vùng giờ nói trên có 57 file, trung bình khoảng 0.54 MiB mỗi file. Mỗi file tốn một lần mở và đọc metadata, nên nhiều file nhỏ làm truy vấn chậm và tốn thao tác đọc. Nhóm thử dùng CETAS của Synapse serverless [@ms-cetas] ghi lại phân vùng đó sang một thư mục tạm (@tbl:cetas).

Table: Gộp một phân vùng giờ bằng CETAS {#tbl:cetas widths=6,4,4}
| Đo lường | Nguồn | Sau CETAS |
|---|---:|---:|
| Số file Parquet | 57 | 16 |
| Tổng dung lượng | 29.44 MiB | 10.54 MiB |
| Số dòng, số `event_id` khác nhau | 108,735 | 108,735 |
| GMV purchase (VND) | 19,812,462,885 | 19,812,462,885 |
| Dữ liệu quét khi đếm dòng | 4 MB | 2 MB |

CETAS giảm 71.9% số file và 64.2% dung lượng, dữ liệu khớp hoàn toàn. CETAS vẫn sinh 16 file vì ghi song song. Đây là thử nghiệm trên một phân vùng, chưa đưa vào luồng chạy định kỳ, và không bảo đảm mọi phân vùng có cùng tỷ lệ.

## Đánh giá bốn luật {#sec:eval}

### Cách đánh giá

Buổi chạy tổng ngày 22/11/2026 gồm ba lượt, cùng `--speed 4` (@tbl:runs). Giữa lượt A và A2, nhóm sửa query theo định nghĩa của luật, không chỉnh ngưỡng theo dữ liệu test: luật 2 đổi tumbling sang hopping, luật 3 chỉ báo giá thấp, luật 4 chỉ báo giảm (`dips`). Precision và recall được tính bằng cách so cảnh báo trong `dbo.alerts` với file ground truth của producer, theo đơn vị riêng của từng luật (@sec:theory-eval).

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

Thời gian cảnh báo trong @tbl:detect là lúc cửa sổ đóng trên trục `event_time`, chưa cộng độ trễ pipeline khoảng 250 ms. Với bản query đã sửa, **ba luật đầu bắt đủ và không báo nhầm, cảnh báo đến trong vòng một phút**. Luật 4 bắt được sự cố thật nhưng bỏ sót sự cố giả lập.

![Tin cảnh báo Telegram trong buổi demo 24/11/2026](../slides/img/crop/telegram.png){#fig:telegram width=9}

@fig:telegram là một tin Telegram thật trong buổi demo 24/11/2026: Function gộp ba cảnh báo bot của cùng một lô thành một tin, mỗi dòng ghi luật, đối tượng, giá trị và ngưỡng.

### Phân tích báo nhầm và bỏ sót

Luật 1 không báo nhầm, có cơ sở từ dữ liệu: trong cả tháng, một người dùng thật có tối đa 3 đơn khác nhau trong một phút, còn ngưỡng là trên 10. Tuy nhiên giá trị đo của bot là 19 (A) và 16 (A2) chứ không phải 20, vì 20 đơn trải trong 60 giây rơi vào hai cửa sổ tumbling. Nếu bot bắt đầu đúng giữa phút, 20 đơn bị cắt thành 10 cộng 10 và lọt hoàn toàn. Đây là cùng loại lỗi đã làm luật 2 bỏ sót ở lượt A. Hai hướng sửa: dùng cửa sổ hopping 60 giây bước 10 giây, hoặc hạ ngưỡng xuống trên 5, vẫn cách xa mức 3 đơn của người thật.

Luật 2 ở lượt A bỏ sót một thiết bị vì 6 tài khoản tạo lúc 09:29:04 đến 09:31:09 bị ranh giới 09:30 cắt thành 3 cộng 3. Sau khi đổi sang hopping, luật bắt đủ và báo ngay khi có tài khoản thứ 4, đổi lại mỗi thiết bị sinh khoảng 10 dòng cảnh báo; Function chặn lặp nên mỗi thiết bị chỉ ra một tin. Precision 100% của luật này phần lớn do giả định mô phỏng: producer gán mỗi người dùng thật một thiết bị riêng, nên dữ liệu chưa kiểm được trường hợp thiết bị dùng chung thật.

Luật 3 ở lượt A báo nhầm hai sản phẩm thật vì giá cao hơn tham chiếu (khoảng 1.98 và 1.50 lần), do luật cũ lấy độ lệch tuyệt đối. Chỉ báo giá thấp đã loại cả hai. Ước tính trên cả tháng, luật mới vẫn gắn cờ 231 đơn thật (66 sản phẩm), tức 0.025% trong 916,930 đơn, trung vị 4 đơn mỗi ngày; luật cũ hai chiều sẽ gắn cờ 1,140 đơn. Các đơn này là giảm giá sâu thật hoặc sản phẩm có giá dao động mạnh.

Luật 4 là kết quả yếu nhất:

- Lượt A dùng chế độ phát hiện cả tăng lẫn giảm. Năm cảnh báo đều nằm sau sự cố giả lập: bốn cảnh báo là đỉnh khi số đơn hồi phục, một là phút cuối của lượt chạy chỉ có một phần dữ liệu. Precision 40% có được chỉ vì công cụ chấm cho phép lệch 2 phút; thực chất lượt A không bắt được sự cố.
- Lượt A2 chỉ báo giảm, ở độ tin cậy 80, không ra cảnh báo nào. Sự cố giả lập chỉ làm số đơn giảm khoảng 40% (từ khoảng 100 đến 120 xuống khoảng 65 đơn mỗi phút), mô hình không coi là bất thường.
- Lượt B có sự cố thật, đơn về 0. Luật báo đúng một lần, 1 phút 41 giây sau khi purchase biến mất, không báo nhầm. Nhưng cả khoảng 18 phút sự cố chỉ có một cảnh báo; khả năng là với lịch sử 10 điểm, mô hình dần coi 0 là bình thường (chưa kiểm chứng).

Như vậy hàm phát hiện bất thường bắt được sụp đổ đột ngột về 0 nhưng bỏ qua sụt giảm một phần và không báo lại khi sự cố kéo dài. Nhóm đề xuất thử độ tin cậy 70 trên cùng dữ liệu, thêm một luật đơn giản so số đơn với trung bình trượt, hoặc đếm đơn theo từng phương thức thanh toán. Các đề xuất này chưa được chạy kiểm chứng.

Giới hạn chung của phép đánh giá: gian lận do nhóm tự tạo theo đúng bốn kiểu đã định nghĩa và khá mạnh (bot 20 đơn mỗi phút so với tối đa 3 đơn của người thật). Kết quả 100% chỉ cho thấy luật bắt được đúng các kiểu này, chưa chứng minh hiệu quả với gian lận thật vốn cố né ngưỡng. Mỗi cấu hình mới chạy một lần.

## Trực quan hóa {#sec:viz}

Nhóm tách hai công cụ theo người dùng: Grafana cho đội vận hành, Power BI cho kinh doanh và quản lý. Grafana đọc Azure SQL, làm mới vài giây một lần và có cảnh báo độ trễ; Power BI có báo cáo nhiều trang, phân quyền theo dòng và chia sẻ qua App. Cả hai đều cập nhật số liệu theo phút vì Stream Analytics tính theo cửa sổ một phút.

### Grafana cho vận hành

![Dashboard Grafana cho đội vận hành](../slides/img/crop/grafana.png){#fig:grafana width=12}

@fig:grafana là dashboard war room trong một lượt chạy, khung 30 phút gần nhất. Các panel trả lời câu hỏi của người trực:

- Đơn mỗi phút: hệ thống có đang bán bình thường không. Trong hình, số đơn quanh 100 mỗi phút, có một đỉnh khoảng 400 rồi giảm gần 0 ở các phút cuối của lượt.
- Phễu view, cart, purchase: nếu đơn giảm mà lượt xem vẫn chạy, vấn đề nằm ở khâu mua chứ không phải không có khách.
- GMV theo sàn và top 10 tỉnh: tiền đang đến từ đâu.
- Độ trễ pipeline: số liệu có còn tin được không. Độ trễ vượt 5,000 ms kéo dài 1 phút thì Grafana gửi cảnh báo Telegram.

Thẻ độ trễ gửi tới Stream Analytics (705 ms trong hình) tính từ `sent_time` của máy producer, nên lẫn lệch đồng hồ giữa máy gửi và Azure như đã nêu ở @sec:latency; nhóm không dùng thẻ này làm số độ trễ. Dashboard và alert rule được nạp từ file trong Git; mọi chỉnh sửa trên giao diện được xuất lại vào file trong Git.

### Dashboard real-time trên Power BI {#sec:pbi-realtime}

Stream Analytics ghi KPI mỗi phút theo sàn và tỉnh vào một streaming dataset của Power BI, khoảng 100 dòng mỗi phút. Tile streaming gốc chỉ hiện dòng mới nhất, không cộng dồn được, nên nhóm dựng một báo cáo trên dataset này với phép tổng rồi ghim các biểu đồ lên dashboard. Dashboard có bốn tile: tổng số đơn, tổng GMV, số đơn theo phút và GMV theo sàn. Câu hỏi nó trả lời là đợt sale đang chạy thế nào ngay lúc này.

![Dashboard real-time trước khi có event mới](../docs/img/tuan-realtime-web-1-truoc.jpg){#fig:rt-before width=12}

![Dashboard real-time sau khoảng một phút](../docs/img/tuan-realtime-web-2-sau.jpg){#fig:rt-after width=12}

@fig:rt-before và @fig:rt-after là hai ảnh chụp dashboard cách nhau khoảng một phút trong lần thử 23/11/2026; số GMV và số đơn tăng theo luồng: tổng số đơn từ 10.515K lên 10.633K, tổng GMV từ 94.80 lên 95.80 tỷ đồng. Trục thời gian hiển thị giờ UTC. Microsoft đã thông báo từ 31/10/2027 không tạo mới được streaming dataset và job Stream Analytics có output Power BI sẽ bị dừng; giải pháp thay thế được đề xuất là Real-Time Intelligence trong Microsoft Fabric [@ms-pbi-streaming; @ms-asa-pbi-output]. Tính năng vẫn dùng được trong thời gian đồ án.

### Báo cáo lịch sử bốn trang {#sec:pbi-report}

Báo cáo lịch sử đọc star schema của lớp gold (@sec:flat-star); riêng trang 4 đọc thêm bảng `dbo.alerts`. Các chỉ số dùng chung được định nghĩa bằng DAX: GMV, số đơn (`DISTINCTCOUNT` của `order_id`), giá trị trung bình mỗi đơn, tỷ lệ chuyển đổi (số phiên có mua chia số phiên có xem) và số đơn gắn cờ gian lận (@tbl:pages).

Table: Bốn trang của báo cáo lịch sử {#tbl:pages widths=3,6,5,3}
| Trang | Nội dung | Câu hỏi trả lời | Ứng với rubric |
|---|---|---|---|
| 1. Tổng quan | GMV, số đơn, giá trị trung bình mỗi đơn, tỷ lệ chuyển đổi; GMV và số đơn theo ngày; GMV theo sàn | Đợt sale đạt bao nhiêu, sàn nào dẫn đầu | Trang tổng quan |
| 2. Sản phẩm và danh mục | Cơ cấu GMV theo danh mục (bấm xuống cấp 2), top 10 thương hiệu, top 10 sản phẩm | Bán chạy nhóm hàng nào, thương hiệu nào | Trang chi tiết |
| 3. Sàn và tỉnh | Bản đồ GMV theo tỉnh, bảng GMV theo sàn và miền | Doanh thu đến từ vùng nào | Filter 1 (sàn, miền) |
| 4. Gian lận và sự cố | Đơn gắn cờ, số cảnh báo, bảng cảnh báo, so sánh nhãn với số đối tượng bị cảnh báo theo luật | Hệ thống bắt được gì, có khớp nhãn không | Filter 2 (luật cảnh báo) |

Mỗi trang có hàng nút chuyển sang ba trang còn lại và các bộ lọc thời gian, sàn; trang 1 và 2 có thêm bộ lọc danh mục.

![Trang 1: tổng quan (15–22/11/2026)](../docs/img/tuan-trang1.jpg){#fig:pbi-p1 width=15}

@fig:pbi-p1 là trang tổng quan, lọc từ 15 đến 22/11/2026: bốn thẻ số ở trên (GMV khoảng 59 tỷ VND, khoảng 6 nghìn đơn, tỷ lệ chuyển đổi 5.04%), GMV và số đơn theo ngày chạy, GMV theo sàn, và hàng nút điều hướng ở dưới. Trên Power BI, nhãn bn là tỷ VND.

![Trang 2: sản phẩm, danh mục (15–21/11/2026)](../docs/img/tuan-trang2.jpg){#fig:pbi-p2 width=15}

@fig:pbi-p2 (lọc từ 15 đến 21/11/2026) cho thấy nhóm electronics chiếm 30.7 trong 42.0 tỷ VND GMV (khoảng 73%) và Apple dẫn đầu thương hiệu. Danh mục và thương hiệu đến từ dữ liệu REES46 thật.

![Trang 3: sàn và tỉnh (15–21/11/2026)](../docs/img/tuan-trang3.jpg){#fig:pbi-p3 width=15}

@fig:pbi-p3 kết hợp bản đồ tỉnh với bảng sàn theo miền, lọc từ 15 đến 21/11/2026: tổng 42.0 tỷ VND, trong đó miền Nam 15.9 tỷ, miền Bắc 14.7 tỷ, miền Trung 11.4 tỷ; Shopee chiếm 26.1 tỷ (khoảng 62%). Các con số này khớp với trọng số nhóm gán khi làm giàu dữ liệu (Shopee 60%, tỉnh theo dân số): sàn và tỉnh là phần giả lập, nên phân bổ theo sàn và miền phản ánh giả định của nhóm, không phải thị trường thật. Báo cáo dùng các phân bổ này để kiểm tra mô hình và phân quyền, không rút ra kết luận kinh doanh. Banner trên bản đồ báo loại visual này sắp ngừng hỗ trợ; đây là hạn chế đã biết, cần đổi sang visual bản đồ khác khi triển khai lâu dài.

![Trang 4: gian lận và sự cố (chụp 23/11/2026)](../docs/img/tuan-trang4.jpg){#fig:pbi-p4 width=15}

@fig:pbi-p4 có bốn thẻ số (87 đơn gắn cờ gian lận, tỷ lệ 1.50%, 69 cảnh báo, khoảng 7 nghìn event đến trễ), bảng danh sách cảnh báo và biểu đồ đặt số event gian lận theo nhãn của từng kịch bản cạnh số đối tượng bị cảnh báo theo từng luật. Ảnh chụp ngày 23/11/2026, trước khi nhóm sửa biểu đồ theo kịch bản: biểu đồ trong ảnh đếm event, còn thẻ số đếm đơn. Hai số trên biểu đồ khác đơn vị (event so với người dùng, thiết bị, sản phẩm) vì bảng cảnh báo không có `order_id`, nên trang chỉ so được theo loại. Luật `payment_outage` không có nhãn trên từng event nên cột nhãn của luật này để trống. Trang này là cách nhìn precision bằng mắt; số chính xác nằm ở @sec:eval.

### Chia sẻ và RLS {#sec:rls}

Phân quyền theo dòng (RLS) được đặt trên semantic model với sáu vai trò (@tbl:rls). Mỗi vai trò là một bộ lọc trên bảng dimension, tự lan xuống bảng fact nên áp cho mọi trang.

Table: Sáu vai trò RLS {#tbl:rls widths=3,6,4}
| Vai trò | Bảng và cột lọc | Giá trị |
|---|---|---|
| Shopee, Tiki, Lazada | `dim_channel[channel]` | `shopee`, `tiki`, `lazada` |
| Bac, Trung, Nam | `dim_province[region]` | `bac`, `trung`, `nam` |

![Gán thành viên vào vai trò RLS Shopee](../docs/img/tuan-rls-security-shopee-thang.jpg){#fig:rls-assign width=10}

Nhóm kiểm tra theo hai cách. Cách thứ nhất là chức năng xem theo vai trò (View as trong Desktop, Test as role trên service): cùng một báo cáo, vai trò Shopee chỉ thấy số liệu sàn Shopee (@fig:rls-shopee), vai trò Bac chỉ thấy các tỉnh miền Bắc (@fig:rls-bac). Cách thứ hai là gán tài khoản thật của hai thành viên vào vai trò Shopee và Tiki (@fig:rls-assign).

![Trang 1 khi xem với vai trò Shopee](../docs/img/tuan-rls-shopee-trang1.jpg){#fig:rls-shopee width=12}

![Trang 3 khi xem với vai trò Bac](../docs/img/tuan-rls-bac-trang3.jpg){#fig:rls-bac width=12}

Trên @fig:rls-bac cũng có banner báo visual bản đồ sắp ngừng hỗ trợ, cùng hạn chế đã nêu ở @sec:pbi-report.

Báo cáo lịch sử và dashboard real-time được đóng gói thành một Power BI App. Người xem có quyền Viewer trong workspace (@fig:workspace), chỉ xem chứ không sửa được, và phải thuộc một vai trò RLS, nếu không sẽ thấy dữ liệu rỗng. App là bản chụp lúc xuất bản, nên sau mỗi lần publish lại báo cáo phải cập nhật App.

![Phân quyền trong workspace Power BI](../docs/img/tuan-workspace.jpg){#fig:workspace width=5}

Hai hạn chế cần biết. RLS chỉ áp cho người có quyền Viewer; Admin, Member và Contributor của workspace luôn thấy toàn bộ dữ liệu [@ms-pbi-rls], nên phải kiểm tra bằng tài khoản Viewer. Bảng `dbo.alerts` không có cột sàn hay miền, nên trang 4 luôn hiện toàn bộ cảnh báo.

### Xem trên điện thoại {#sec:mobile}

Cả bốn trang có bố cục riêng cho điện thoại: thẻ số xếp dọc, biểu đồ rộng bằng màn hình, bảng cho vuốt ngang, vẫn giữ hàng nút điều hướng và bộ lọc. Nhóm thử trên ứng dụng Power BI của điện thoại thật (@fig:mobile-p1); dashboard real-time cũng xem được trên điện thoại (@fig:mobile-rt).

![Trang 1 trên điện thoại (locale tiếng Việt, dấu phẩy thập phân)](../docs/img/tuan-mobile-trang1-a.jpg){#fig:mobile-p1 width=5.5}

![Real-time trên điện thoại (locale tiếng Việt)](../docs/img/tuan-realtime-phone.jpg){#fig:mobile-rt width=5.5}

## Demo {#sec:demo}

Video demo dài khoảng 3 phút, quay trong một lượt chạy thật trên cloud. Màn hình chia năm ô: producer, Grafana, dashboard real-time của Power BI, metric của Stream Analytics và Telegram, (@fig:demo). Trong video, cảnh báo bot, săn voucher, sai giá và sự cố thanh toán lần lượt về Telegram. Thời gian phát hiện được đo ở lượt chạy 22/11 (@tbl:detect), không đo trong buổi quay demo. Đường dẫn video nằm ở Phụ lục B.

![Bố cục màn hình trong video demo](../slides/img/demo-layout.png){#fig:demo width=13}

# QUẢN LÝ DỰ ÁN, CHI PHÍ VÀ GIỚI HẠN {#sec:pm}

## Làm việc chung trên một tài nguyên cloud {#sec:teamwork}

Cả bốn thành viên làm trên cùng một resource group. Ba thành viên có quyền Contributor; quyền dữ liệu được cấp theo việc từng người làm (@tbl:iam). Phần lớn hạ tầng do Terraform quản lý với state chung có khóa; các ngoại lệ tạo hoặc chỉnh tay được ghi ở @sec:iac.

Việc của nhóm được quản lý trên GitHub:

- Issue: mỗi issue có người phụ trách, milestone theo tuần, việc phải chờ (gắn bằng quan hệ blocked by của GitHub) và điều kiện xong. Issue trễ giữ nguyên milestone cũ để thấy tiến độ thật, không dời sang tuần sau.
- Kanban: một GitHub Project theo dõi trạng thái từng issue (@fig:gh-project).
- Pull request: không commit thẳng vào nhánh chính. @fig:gh-ruleset là ba quy tắc của ruleset: bắt buộc pull request, bắt buộc status check và chặn force push. Theo cấu hình repo, pull request cần một lượt duyệt, hai check bắt buộc là `lint-test` và `tf-validate`, và nhánh chính không xóa được.
- CODEOWNERS: mỗi thư mục có chủ và một người duyệt dự phòng; pull request chạm thư mục nào thì tự động mời người đó duyệt.
- Duyệt là kiểm chứng: người duyệt chạy lại test, chạy lại script để so kết quả và chạy `terraform plan` thật, không tin số trong mô tả pull request.

![Bảng kanban trên GitHub Project](../docs/images/github-project.png){#fig:gh-project width=12}

![Ruleset bảo vệ nhánh chính](../slides/img/crop/github-ruleset.png){#fig:gh-ruleset width=12}

@tbl:milestones là số liệu GitHub lấy ngày 24/11/2026. Tổng cộng 70 issue và 41 pull request, trong đó 40 đã merge. Pull request đã merge chia theo tác giả: 17, 12, 6 và 5. Có 22 lượt duyệt đồng ý và 6 lượt yêu cầu sửa.

Table: Issue theo milestone (ngày 24/11/2026) {#tbl:milestones widths=4,3,3,3}
| Milestone | Hạn | Đã đóng | Còn mở |
|---|---|---:|---:|
| Tuần 1 | 02/11 | 21 | 0 |
| Tuần 2 | 09/11 | 19 | 0 |
| Tuần 3 | 16/11 | 13 | 0 |
| Tuần 4 | 23/11 | 10 | 7 |
| Tổng | | 63 | 7 |

Bảy issue còn mở lúc đó đều là báo cáo, benchmark, buổi chạy demo và slide.

## Chi phí thực tế {#sec:cost}

Số chi phí lấy từ Cost Management, phạm vi resource group, loại chi phí thực tế của tháng 11/2026 (@tbl:cost). Dữ liệu của Cost Management có độ trễ: tài liệu ghi tới 72 giờ với gói trả theo mức dùng, và Azure for Students không nằm trong danh sách offer được hỗ trợ chính thức [@ms-cost-mgmt]. Thực tế nhóm vẫn đọc được số. Số trong bảng lấy bằng truy vấn Cost Management API ngày 04/12/2026, sau khi tháng kết thúc để số đã đủ; lệnh truy vấn nằm trong tài liệu của repo.

Table: Chi phí tháng 11/2026 theo dịch vụ {#tbl:cost widths=6,3,7}
| Dịch vụ | USD | Ghi chú |
|---|---:|---|
| Event Hubs | 1.085 | tính theo giờ tồn tại |
| Stream Analytics | 0.661 | theo giờ chạy (quan sát hóa đơn của nhóm) |
| Synapse Analytics | 0.366 | tính theo dữ liệu quét |
| Storage | 0.235 | chủ yếu thao tác đọc |
| SQL Database, Functions | 0 | free offer, free grant |
| **Tổng** | **2.347** | Cost Management, lấy ngày 04/12/2026 |

Tổng chi phí khoảng 7.8% budget 30 USD mỗi tháng. Hai dịch vụ tính theo giờ chiếm khoảng 75% tổng: Event Hubs tính khi namespace tồn tại, Stream Analytics tính theo số streaming unit trong mỗi giờ job chạy (giá niêm yết 0.4344 USD/SU-giờ, tức khoảng 0.145 USD mỗi giờ ở 1/3 SU [@ms-asa-pricing]). Theo quan sát của nhóm, chi phí Stream Analytics chỉ phát sinh trong các giờ job chạy. Synapse tăng mạnh sau 21/11, cùng lúc với thao tác đọc của Storage; khả năng do Power BI làm mới và truy vấn view gold đọc nhiều file Parquet nhỏ, chưa kiểm chứng từng truy vấn.

![Chi phí theo dịch vụ, chụp ngày 24/11/2026](../docs/images/cost-by-service.png){#fig:cost width=12}

@fig:cost chụp ngày 24/11/2026, khi tổng là 2.14 USD. Bảng lấy ngày 04/12 nên có thêm chi phí buổi quay demo và phần dữ liệu Cost Management về trễ.

Theo số lấy ngày 24/11, chi phí dồn vào bảy ngày có buổi test: các buổi test đầu cuối 14 đến 17/11, test cảnh báo 21/11, buổi chạy tổng 22/11 và thử dashboard real-time 23/11. Bài học lớn nhất xảy ra ngày 15 đến 16/11: sau khi chạy `apply` qua CI, nhóm quên hủy Event Hubs, namespace sống 26.5 giờ, tốn khoảng 0.80 USD, gần 40% chi phí tính đến 24/11. Nếu quên Stream Analytics cả tuần, chi phí sẽ khoảng 24 USD theo giá niêm yết, gần hết budget. Từ đó mỗi buổi test kết thúc bằng ba bước kiểm tra ở @sec:ops. Các tài nguyên không tốn tiền khi rảnh (Functions, SQL free offer, Synapse serverless, storage) được giữ nguyên, chỉ Event Hubs và Stream Analytics bị bật tắt.

![Budget 30 USD và các mức cảnh báo](../slides/img/crop/budget.png){#fig:budget width=10}

Budget `budget-megasale` đặt 30 USD mỗi tháng, gửi email ở các mức 50%, 80%, 100% và theo dự báo (@fig:budget). Azure SQL dùng free offer: mỗi tháng 100,000 vCore-giây và 32 GB dữ liệu, hết hạn mức thì database tự tạm dừng tới tháng sau thay vì tính tiền [@ms-sql-free]. Ngày 24/11 database còn 82,953 vCore-giây, tức đã dùng khoảng 17% hạn mức (@fig:sql-free).

![Hạn mức còn lại của Azure SQL free offer](../slides/img/crop/sql-free.png){#fig:sql-free width=11}

## Quota và giới hạn {#sec:quota}

Mỗi giới hạn dưới đây đều ảnh hưởng tới một quyết định thiết kế (@tbl:quota).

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

Đồ án không tạo máy ảo nên không cần quan tâm quota vCPU theo region.

# KẾT LUẬN {#sec:conclusion}

## Trả lời câu hỏi nghiên cứu

@tbl:answers trả lời ba câu hỏi đặt ra ở @sec:questions bằng các số đo của nhóm.

Table: Trả lời ba câu hỏi nghiên cứu {#tbl:answers widths=4,9,3}
| Câu hỏi | Trả lời | Mục |
|---|---|---|
| 1. Phát hiện nhanh và đúng đến đâu? | Độ trễ xử lý ước tính khoảng 250 ms; KPI hiện sau 1 đến 3 phút. Luật 1 đến 3: precision và recall 100%, cảnh báo sau 31 đến 46 giây. Luật 4: bắt sự cố thật về 0 sau 1 phút 41 giây, bỏ sót sự cố giảm 40% | @sec:latency, @sec:eval |
| 2. Lưu thế nào để đọc nhanh và rẻ? | Parquet nhỏ hơn CSV nén 58%, đọc nhanh hơn 1.9 đến 5 lần; phân vùng theo giờ giảm dữ liệu quét từ 47 MB xuống 16 MB; CETAS giảm 71.9% số file. Ở khoảng 1 GB, laptop nhanh hơn Synapse serverless (2.37 s so với 86.6 s) | @sec:storage, @sec:laptop-cloud |
| 3. Tốn bao nhiêu, vướng giới hạn nào? | 2.347 USD cho tháng 11/2026; 1 TU Event Hubs giới hạn tốc độ phát lại ở mức 4 lần nhịp gốc; giới hạn receiver, Telegram và free offer SQL đều dẫn tới quyết định thiết kế cụ thể | @sec:cost, @sec:quota |

Với đoạn mất đơn thật dạng 14/11/2019, luật 4 báo đúng sau 1 phút 41 giây trên trục event time (cộng thêm độ trễ pipeline khoảng 250 ms) thay vì sáng hôm sau, với chi phí vài USD cho cả đồ án. Mục tiêu này mới đạt một phần: luật 4 vẫn bỏ sót sụt giảm 40%.

## Hạn chế

- Chưa đo tốc độ đọc từ Event Hubs.
- Độ trễ end-to-end là phép cộng hai phép đo riêng; độ trễ theo region mới có hai lần đo mỗi region. Phần chênh của metric `InputEvents` so với số event gửi chưa giải thích được.
- Luật 4 bỏ sót sự cố giảm một phần và chỉ báo một lần trong sự cố kéo dài. Luật 1 có rủi ro bỏ lọt khi bot bị ranh giới cửa sổ cắt đôi.
- Gian lận do nhóm tự tạo và khá mạnh; kết quả 100% chưa chứng minh hiệu quả với gian lận thật. Luật 2 không kiểm được báo nhầm với thiết bị dùng chung.
- Sàn và tỉnh là dữ liệu giả lập, nên phân bổ theo sàn và miền trong báo cáo không phản ánh thị trường thật.
- `dim_date` chỉ có các giờ có event; lớp gold là view đọc `silver.events`, nên mỗi lần đọc quét toàn bộ lịch sử, không tỉa phân vùng.
- Grafana chạy trên máy cá nhân; streaming dataset của Power BI sẽ ngừng tạo mới từ 31/10/2027.
- Nguyên nhân sự cố trong dữ liệu REES46 không được biết.

## Hướng phát triển

- Chạy lại luật 4 với độ tin cậy 70 và thêm luật so số đơn với trung bình trượt hoặc đếm đơn theo phương thức thanh toán; đổi luật 1 sang cửa sổ hopping.
- Chạy kịch bản gian lận yếu hơn ở nhiều vị trí ranh giới cửa sổ để chỉnh ngưỡng.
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
<!-- Video demo (khoảng 3 phút): <link sẽ cập nhật> -->

