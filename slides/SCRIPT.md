# Kịch bản thuyết trình bản 2 (rút gọn 33 slide)

Ước tính theo số từ (2.8 từ/giây): **16:45** cho các slide đã có lời nói.

## Phần 1 · Mở đầu · Sơn (khoảng 3:29)

### Slide 1 · Bìa (≈ 18 giây)

- Chào thầy và các bạn. Nhóm em trình bày trung tâm giám sát Mega Sale real-time cho thương hiệu điện tử bán đa sàn.
- [click] Bên phải là đường đi của một event, [click] từ producer đến Power BI. Em là Sơn, em mở đầu và kết thúc.

### Slide 2 · Sự cố 18:10 (≈ 28 giây)

- Đây là dữ liệu thật: lúc 18:10 UTC ngày 14/11/2019, đơn mua về 0 trong khoảng 38 giờ, lượt xem vẫn vài nghìn mỗi phút.
- Báo cáo cuối ngày thì sáng hôm sau mới biết. Câu hỏi của nhóm: làm sao biết trong vài phút?
- Lượt xem là đường trên, đơn mua là đường dưới; ngay trước lúc về 0 còn có một đỉnh khoảng 200 đơn mỗi phút. Nhóm không đoán nguyên nhân sự cố.

### Slide 3 · Bốn rủi ro (≈ 31 giây)

- Bối cảnh giả định: thương hiệu điện tử bán trên Shopee, Lazada, Tiki. Ba nhóm người dùng cần: vận hành, kinh doanh, quản lý từng sàn. Họ cần real-time, cảnh báo tự động và phân quyền.
- [click] Bot gom hàng, [click] săn voucher, [click] sai giá, [click] sự cố thanh toán: bốn rủi ro thiệt hại tính theo phút.
- Mỗi rủi ro có hậu quả cụ thể: khách thật hết hàng, mất tiền khuyến mãi, bán lỗ từng đơn, mất doanh thu từng phút.

### Slide 4 · Mục tiêu và phạm vi (≈ 26 giây)

- Nhóm làm đúng bốn luật, không làm boom hàng COD.
- [click] Ba thước đo: precision và recall, [click] độ trễ, [click] chi phí cloud thật.
- [click] Theo phân loại môn học: bài toán thu thập, xử lý luồng, lưu trữ và trực quan; dữ liệu là dataset REES46 phát lại thành luồng event.
- Ít luật nhưng đo được từng luật bằng số, thay vì nhiều luật mà không biết đúng hay sai.

### Slide 5 · Kiến trúc toàn cảnh (≈ 43 giây)

- Đây là kiến trúc nhóm tự vẽ. Ba luồng và một lớp điều khiển.
- Luồng real-time màu xanh: producer vào Event Hubs, Stream Analytics tính KPI và bốn luật mỗi phút, đẩy sang Power BI. Luồng vận hành màu cam: Azure SQL cho Grafana, Function gửi Telegram. Luồng lịch sử màu xanh lá: Data Lake, Synapse, Power BI.
- Nét đứt màu tím là điều khiển: mọi thứ là code trong Git, GitHub Actions chạy Terraform, đăng nhập bằng OIDC.
- Số từ một đến mười ba trên hình là thứ tự dữ liệu đi, chữ A đến E là các mối điều khiển. Dữ liệu tham chiếu gồm bảng giá 189 nghìn sản phẩm và 34 tỉnh, nạp từ Git.

### Slide 6 · Đường đi một event (≈ 22 giây)

- [click] Producer tới Event Hubs khoảng 120 mili giây, [click] Event Hubs tới Stream Analytics khoảng 130; đo riêng rồi cộng nên chỉ là ước tính.
- [click] KPI hiện sau một đến ba phút vì cố ý chờ cửa sổ một phút và event trễ 60 giây. [click] Cảnh báo tới Telegram sau một đến hai phút theo video demo.

### Slide 7 · Công nghệ và nhóm dịch vụ (≈ 41 giây)

- Mỗi chặng một công nghệ, kèm nhóm dịch vụ. Không có máy ảo nên không có IaaS.
- [click] Nhận dữ liệu: Event Hubs, PaaS, nói được giao thức Kafka. [click] Xử lý: Stream Analytics, PaaS, viết bằng SQL. [click] Lưu: Data Lake và Synapse, PaaS, Synapse tính tiền theo lượng quét. [click] Hiển thị: Power BI là SaaS, Grafana tự vận hành trên máy cá nhân. [click] Cảnh báo: Functions là FaaS. [click] Hạ tầng: Terraform và Actions.
- Chuyển: Minh sẽ trình bày dữ liệu.
- Lý do chọn: cả bảy dịch vụ đều do Azure vận hành, nhóm không phải cài hay vá máy chủ, nên bốn sinh viên tập trung vào bài toán.

## Phần 2 · Dữ liệu và Kafka · Minh (khoảng 1:43)

### Slide 8 · Dữ liệu REES46 (≈ 37 giây)

- Dữ liệu REES46 tháng 11/2019: khoảng 67 triệu rưỡi event, 3.7 triệu người dùng. Nén CSV 2.86 GB, Parquet 1.19 GB, phát lại JSON khoảng 43 GB.
- Có đợt sale thật ngày 17/11 gấp 8 lần ngày thường, và hai khoảng đơn về 0 dài 38 và 12 giờ. Nhóm không đoán nguyên nhân, chỉ dùng làm phép thử. Gian lận do nhóm chèn vào, có nhãn, để tính precision và recall.
- Chọn tháng này vì có đủ hai thứ cần cho demo: một đợt sale thật và một sự cố thật; dòng trùng khoảng 100 nghìn đã được loại khi đọc.

### Slide 9 · Event Hubs và Kafka (≈ 21 giây)

- Producer Python dùng thư viện Kafka: chạy Kafka local lúc phát triển, lên cloud chỉ đổi cấu hình.
- [click] Hub có 4 partition, [click] hai policy tách quyền gửi và nghe, [click] key là mã người dùng để giữ thứ tự theo người, [click] đọc song song, [click] một đơn vị nhận kịp khoảng 1,000 event mỗi giây.

### Slide 10 · Tốc độ đọc và ghi (≈ 23 giây)

- [click] Ghi: Kafka local khoảng 37,500 event mỗi giây; [click] Event Hubs một đơn vị nhận kịp 1,000, [click] ổn định 1,500, ngắn hạn 2,266.
- [click] Đọc Kafka local khoảng 700,000. [click] Đọc Event Hubs chưa đo. [click] Giới hạn tài liệu: ra 4,096 event mỗi giây.
- Vì sao phát lại ×4: đỉnh dữ liệu 243 nhân 4 khoảng 970, dưới 1,000.

### Slide 11 · Độ trễ theo region (≈ 22 giây)

- Nhóm đo ba region, mỗi nơi hai lần: [click] japaneast khoảng 118 và 122 mili giây, [click] koreacentral thấp nhất, 107 và 98, [click] centralindia 126 và 115.
- [click] Chênh nhau vài chục mili giây, nhưng chỉ hai lần đo nên chưa kết luận chắc. [click] Chỉ đo ack tới Event Hubs, [click] máy ở Việt Nam, [click] không lỗi.

## Phần 3 · Xử lý luồng và lưu trữ · Thắng (khoảng 3:06)

### Slide 12 · Một query, bảy đầu ra (≈ 23 giây)

- Một query Stream Analytics, một file SQL trong Git, đọc Event Hubs một lần vì mỗi partition chỉ cho 5 người đọc.
- [click] Một đầu ra Power BI, [click] hai vào Data Lake, [click] ba vào Azure SQL, [click] một gọi Function.
- Toàn bộ logic nằm trong file SQL đó, được Terraform nạp vào job, nên thay đổi nào cũng qua review.

### Slide 13 · Bốn luật (≈ 34 giây)

- [click] Bot: cửa sổ tumbling một phút. [click] Săn voucher: cửa sổ hopping mười phút, vì cố ý cửa sổ cố định cắt 6 thành 3 cộng 3. [click] Sai giá: JOIN bảng giá tham chiếu. [click] Sự cố thanh toán: hàm phát hiện bất thường có sẵn.
- Ba luật đầu precision và recall 100% trên mẫu nhỏ có nhãn. Luật bốn bắt được sự cố về 0 nhưng chưa bắt mức giảm 40%; nhóm chưa thử hạ ngưỡng.
- Kỹ thuật nào cũng có sẵn trong Stream Analytics, nhóm không tự viết thuật toán.

### Slide 14 · Event time (≈ 25 giây)

- [click] Tính theo giờ xảy ra hay giờ đến? [click] Event cuối phút N đến muộn sang N cộng 1. [click] Theo giờ đến thì lệch mà không báo lỗi. [click] Bẫy: trễ quá mức chờ 60 giây bị đổi timestamp.
- [click] Chạy 17/11: khớp 16 trên 16 phút, nhưng trễ chỉ 50 giây nên chưa thử được bẫy. [click] Đánh đổi: số liệu chậm một đến ba phút.

### Slide 15 · Bronze, silver, gold (≈ 29 giây)

- [click] Bronze: Stream Analytics ghi Parquet nguyên trạng vào Data Lake, mỗi phút một file. [click] Silver: view Synapse ép kiểu, bỏ trùng. [click] Gold: star schema cho báo cáo.
- Silver và gold chỉ là view nên không copy dữ liệu; [click] đường dẫn theo năm, tháng, ngày, giờ để truy vấn đọc đúng phần cần.
- Cái hay của cách này là rẻ: serverless chỉ tính tiền theo lượng quét, khi không ai xem thì gần như không tốn gì.

### Slide 16 · Star schema (≈ 25 giây)

- [click] Gold là một bảng sự kiện và năm bảng chiều: ngày theo giờ, sản phẩm, sàn, tỉnh, thanh toán.
- [click] Hàm filepath lấy cột partition. [click] Lọc partition trên bảng thô trước rồi mới bỏ trùng. [click] Chỉ là view, tính tiền theo lượng quét.
- Mô hình sao giúp Power BI tính GMV, số đơn, chuyển đổi bằng các phép đơn giản trên một bảng sự kiện.

### Slide 17 · Vì sao Parquet nhanh (≈ 28 giây)

- [click] Cùng truy vấn cả tháng: CSV nén 60 giây, JSON nén 58. [click] Parquet chuyển lại 32 giây; file Parquet gốc 12 giây, chưa đo nguyên nhân chênh. Nhanh hơn CSV khoảng 5 lần.
- [click] Dung lượng 1.19 GB so với 2.86 GB. [click] Lưu theo cột: Synapse chỉ quét 330 MB. [click] Nén theo cột. [click] Thống kê min max. [click] Gộp file nhỏ bằng CETAS giảm 64% dung lượng, thử một giờ, chưa vào luồng.

### Slide 18 · Laptop và cloud (≈ 22 giây)

- [click] Ở 1.2 GB, laptop 32 luồng chạy 0.56 giây, một luồng 7 giây. [click] Synapse serverless 87 giây, lần đầu 102. Laptop nhanh hơn, có thể do phép đếm khác nhau, chưa kiểm chứng.
- [click] Cloud thắng ở chỗ khác: chạy liên tục, nhiều người đọc, khoảng 0.011 USD mỗi lần. Tuấn trình bày phần người dùng thấy.

## Phần 4 · Vận hành: Grafana và Telegram · Sơn (khoảng 1:13)

### Slide 19 · Grafana và Power BI (≈ 24 giây)

- [click] Grafana cho vận hành, Power BI cho kinh doanh. [click] Nguồn: Azure SQL và Synapse. [click] Cả hai theo phút. [click] Grafana một alert độ trễ. [click] Power BI có phân quyền RLS.
- So sánh đúng là theo mục đích, vận hành và kinh doanh, không phải bên nào nhanh hơn; Grafana làm mới trang mỗi vài giây nhưng số liệu vẫn theo phút.

### Slide 20 · Grafana war room (≈ 25 giây)

- [click] Đơn mỗi phút: bình thường khoảng 100, vọt 400 rồi về 0 lúc 04:22, đúng kịch bản sự cố. [click] Phễu: lượt xem vẫn chạy khi đơn về 0. [click] GMV theo sàn và độ trễ; vượt 5,000 mili giây trong một phút thì alert tới Telegram. Top 10 tỉnh cho thấy tiền đến từ đâu.
- Grafana chạy trên máy cá nhân, đọc Azure SQL, dashboard nạp từ Git.

### Slide 21 · Telegram (≈ 24 giây)

- [click] Đây là tin thật: một tin gộp ba cảnh báo bot, mỗi người 12 đơn một phút, ngưỡng 10. [click] Function gộp lô thành một tin. [click] Chặn lặp 10 phút. [click] Vì Telegram chỉ nhận 20 tin mỗi phút. [click] Gọi thẳng Bot API.
- Mỗi tin có số cảnh báo, giờ, tên luật, đối tượng và ngưỡng, nên đội trực biết ngay phải làm gì.

## Phần 5 · Power BI · Tuấn (khoảng 1:38)

### Slide 22 · Dashboard real-time (≈ 23 giây)

- [click] Tile ghim từ báo cáo, vì tile streaming gốc chỉ hiện dòng mới nhất. [click] Kinh doanh xem lúc sale. [click] Sale chạy thế nào ngay lúc này? [click] Đơn tăng mỗi phút không cần làm mới. [click] Microsoft sẽ ngừng real-time streaming từ 31/10/2027.
- Số liệu tính theo cửa sổ một phút của Stream Analytics nên cập nhật theo phút.

### Slide 23 · Báo cáo bốn trang (≈ 35 giây)

- Trang một tổng quan: GMV, số đơn, giá trị mỗi đơn, chuyển đổi; Shopee dẫn đầu. Trang hai sản phẩm: electronics khoảng 30.7 tỷ, Apple dẫn đầu thương hiệu. Trang ba sàn và tỉnh: bản đồ và bảng sàn theo miền, miền Nam cao nhất. Trang bốn gian lận: 87 đơn gắn cờ, đặt nhãn thật cạnh số đối tượng bị cảnh báo, hai số khác đơn vị.
- Hàng nút điều hướng ở chân mọi trang; bộ lọc dùng chung.
- Trang bốn là cách nhìn precision bằng mắt: nhãn thật nằm cạnh kết quả cảnh báo.

### Slide 24 · RLS và Power BI App (≈ 25 giây)

- [click] Sáu vai trò: ba sàn, ba miền. [click] Ảnh là báo cáo ở vai trò Shopee, thử bằng tài khoản thật. [click] Chia sẻ qua Power BI App. [click] Hạn chế: chỉ áp cho người xem; quản trị vẫn thấy hết.
- Thắng thuộc vai trò Shopee, Minh vai trò Tiki khi thử; bảng cảnh báo chưa có cột sàn nên trang bốn chưa lọc theo sàn được.

### Slide 25 · Mobile (≈ 15 giây)

- [click] Báo cáo có bố cục riêng cho điện thoại, thử trên máy thật. [click] Có hàng nút chuyển trang. [click] Cùng bộ lọc. [click] Ba ảnh là trang một, ba và bốn. [click] Mobile là một yêu cầu của đề.

## Phần 6 · Hạ tầng, chi phí và kết · Sơn (khoảng 5:36)

### Slide 26 · Terraform và OIDC (≈ 27 giây)

- Toàn bộ hạ tầng là code Terraform: [click] nhánh, [click] pull request, [click] CI bắt buộc, [click] merge, [click] chạy workflow. [click] GitHub Actions đăng nhập Azure bằng OIDC, không có client secret. [click] State trên Blob có khóa xóa. [click] Plan báo đỏ nếu có hủy tài nguyên.
- State của Terraform nằm trên Blob, region giới hạn trong năm vùng được phép; mỗi buổi test là bật rồi tắt Event Hubs ngay sau đó.

### Slide 27 · Chi phí thật (≈ 22 giây)

- Cả đồ án 2.14 USD trên budget 30 USD, theo Cost Management ở portal. Event Hubs 1.07 và Stream Analytics 0.55 là hai dịch vụ tính theo giờ.
- Bài học: một lần quên tắt Event Hubs 26.5 giờ, khoảng 0.80 USD, từng chiếm hai phần ba hóa đơn. Từ đó test xong là tắt. Số này chưa gồm buổi quay demo.

### Slide 28 · Quota (≈ 24 giây)

- [click] Event Hubs vào 1,000 ra 4,096 event. [click] Stream Analytics 5 người đọc. [click] SQL miễn phí 100,000 vCore-giây. [click] Telegram 20 tin. [click] Năm region. [click] Power BI Pro đến 18/12. [click] Budget 30 USD.
- Mỗi giới hạn đều có cách xử lý trong thiết kế: phát lại tối đa gấp bốn, đọc một lần chia nhánh, chỉ bật Grafana khi cần, Function gộp tin.

### Slide 29 · Bảo mật (≈ 25 giây)

- [click] SQL và Synapse chỉ Entra ID, không mật khẩu SQL; Stream Analytics ghi SQL bằng managed identity. [click] Policy chỉ gửi, chỉ nghe; Grafana chỉ đọc. [click] Secret ngoài Git.
- Nói thẳng: Event Hubs dùng SAS, Stream Analytics ghi Storage bằng account key.
- Quyền tối thiểu: thành viên chỉ đọc dữ liệu data lake, riêng SQL và Synapse đăng nhập bằng tài khoản Entra của từng người.

### Slide 30 · Demo (≈ 195 giây)

- Mời thầy xem video ba phút: năm ô, để ý đồng hồ ở góc dưới và Telegram bên phải. Sự cố thanh toán báo sau khoảng hai phút; bot, săn voucher, sai giá cũng báo về Telegram.

### Slide 31 · Làm việc nhóm (≈ 16 giây)

- Năm tuần, 70 issue, 41 pull request; mọi thay đổi vào main qua PR và CI. Issue trễ giữ nguyên milestone để thấy tiến độ thật.
- Bốn người dùng chung một resource group, mỗi người một quyền, và mọi thay đổi đều qua review.

### Slide 32 · Kết luận (≈ 25 giây)

- Quay lại câu hỏi đầu: sự cố 18:10 báo về điện thoại sau khoảng hai phút, chi phí 2.14 USD.
- [click] Đạt: ba luật đầu đúng 100% trên mẫu nhỏ. [click] Chưa đạt: luật bốn chưa bắt mức giảm vừa, chưa đo độ trễ đầu cuối. [click] Tiếp theo: chỉnh ngưỡng, thay Power BI real-time trước 2027. [click] Cảm ơn thầy và các bạn, mời đặt câu hỏi.

### Slide 33 · Tài liệu tham khảo (≈ 2 giây)

- Để sẵn, không nói.
