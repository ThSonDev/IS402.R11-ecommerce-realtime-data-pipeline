"""Speaker script v2: slides added for the rubric (ids with a fraction) and replacements of notes after the rubric fixes."""

RAW_NEW = {
    12: ("Bản đồ công nghệ", [
        "Mỗi chặng của luồng dùng một công nghệ, và mỗi lựa chọn có lý do. Cột giữa là nhóm dịch vụ theo cách phân loại của môn học: PaaS, FaaS, SaaS. Nhóm không dùng máy ảo nên không có IaaS: không phải cài hay vá máy chủ.",
        "[click] Nhận dữ liệu: Event Hubs là PaaS, nói được giao thức Kafka, tách quyền gửi và nghe. [click] Xử lý: Stream Analytics, cũng PaaS, viết bằng SQL, có sẵn event time và hàm học máy. [click] Lưu: Data Lake và Synapse serverless, PaaS, vì Parquet rẻ và serverless tính tiền theo lượng quét. [click] Hiển thị: Power BI là SaaS cho kinh doanh, Grafana cho vận hành. [click] Cảnh báo: Functions là FaaS, tính tiền theo lần chạy, Telegram nhận trên điện thoại. [click] Hạ tầng: Terraform và GitHub Actions, để mọi thứ là code.",
        "Hai chỗ cần nói rõ: Azure SQL là PaaS, Entra ID là SaaS; và Grafana là phần duy nhất không chạy trên cloud, nó chạy trên máy cá nhân của mình. Chuyển: Hệ thống tốt đến đâu cũng phụ thuộc dữ liệu đầu vào. Minh sẽ trình bày phần dữ liệu."]),
    13: ("Nguồn dữ liệu", [
        "Mình bắt đầu từ dữ liệu, vì hệ thống tốt đến đâu cũng chỉ đúng khi dữ liệu đầu vào đúng.",
        "Nhóm dùng bộ REES46 trên Kaggle, tháng 11 năm 2019: khoảng 67 triệu rưỡi event, 3.7 triệu người dùng. File gốc nén CSV nặng 2.86 GB, chuyển sang Parquet còn 1.19 GB. Nếu phát lại cả tháng dưới dạng JSON, mỗi event khoảng 637 byte, tổng khoảng 43 GB, lớn hơn RAM của một máy.",
        "Chọn đúng tháng này vì có một đợt sale thật, ngày 17/11 gấp khoảng 8 lần ngày thường, và hai khoảng đơn mua về 0, dài khoảng 38 giờ và 12 giờ trong khi lượt xem vẫn chạy. Nhóm không đoán nguyên nhân, chỉ dùng chúng làm phép thử thật cho luật sự cố thanh toán.",
        "Chi tiết nhỏ: biểu đồ đếm trên dữ liệu gốc, chưa bỏ dòng trùng. Có khoảng 100 nghìn dòng trùng đã được loại khi đọc, và chỉ 1.4% event là đơn mua."]),
    17.3: ("Tốc độ đọc và ghi", [
        "Về tốc độ đọc và ghi, nhóm đo cả hai chiều, và nói rõ chiều nào chưa đo.",
        "[click] Chiều ghi: producer ghi vào Kafka local được khoảng 37,500 event mỗi giây. [click] Vào Event Hubs một đơn vị, nhận kịp hoàn toàn đến 1,000 event mỗi giây. [click] Ổn định khoảng 1,500, và vượt ngắn hạn tới 2,266 trong chừng một phút.",
        "[click] Chiều đọc: một consumer đọc từ Kafka local ổn định khoảng 700,000 event mỗi giây, tức khoảng 430 MB mỗi giây; nếu dữ liệu vừa ghi còn trong bộ nhớ đệm thì từ 1 đến 2 triệu. [click] Đọc từ Event Hubs thì nhóm chưa đo, vì cần khóa chỉ-nghe; mình không đưa số nào ở đây.",
        "[click] Về giới hạn theo tài liệu: một đơn vị cho vào 1 MB mỗi giây hoặc 1,000 event, và ra 2 MB mỗi giây hoặc 4,096 event. Với event của nhóm, giới hạn có tác dụng là dung lượng chứ không phải số event."]),
    17.6: ("Độ trễ theo region", [
        "Còn độ trễ khi đặt server ở các region khác nhau thì nhóm đo ở ba region được phép: Nhật Đông, Hàn Quốc Trung và Ấn Độ Trung.",
        "[click] Mỗi region nhóm gửi 2,000 event 600 byte, 50 event mỗi giây, đo từ lúc gọi gửi đến lúc nhận xác nhận, hai lần. Japaneast trung bình khoảng 118 và 122 mili giây. [click] Koreacentral thấp nhất cả hai lần, khoảng 107 và 98. [click] Centralindia khoảng 126 và 115.",
        "[click] Về phân vị, p50 là 94, 79 và 94 mili giây; p95 nằm trong khoảng 110 đến 190. Kết luận thận trọng: ba region chênh nhau vài chục mili giây, koreacentral nhỉnh hơn, nhưng chỉ hai lần đo nên chưa kết luận chắc.",
        "[click] Giới hạn của phép đo: chỉ đo xác nhận từ producer tới Event Hubs; đo đầu cuối qua Stream Analytics chỉ có ở japaneast. [click] Máy đo ở Việt Nam, sáu lần đều không lỗi. [click] Namespace tạm đã được xóa ngay sau khi đo, để không tốn tiền."]),
    24.6: ("Vì sao Parquet nhanh", [
        "Trước khi đưa số, mình giải thích vì sao Parquet nhanh.",
        "[click] Cùng một truy vấn tổng hợp trên cả tháng, đo bằng DuckDB, median ba lần: CSV nén gzip 60.49 giây, JSON nén 58.57 giây. [click] Parquet chuyển lại bằng DuckDB 31.63 giây, và file Parquet gốc của nhóm 11.83 giây; hai file cùng định dạng, khác cách ghi, nhóm chưa đo nguyên nhân chênh lệch. Tức nhanh hơn CSV nén khoảng 5 lần, dù laptop đo chỉ có 4 luồng.",
        "[click] Về dung lượng: CSV nén 2.86 GB, JSON nén 3.30 GB, Parquet 1.19 GB, nhỏ hơn khoảng 58%. [click] Lý do thứ nhất là lưu theo cột: truy vấn chỉ đọc cột cần. Trên Synapse, truy vấn chỉ quét 330 MB dù file là 1.19 GB, vì chỉ cần bốn cột. [click] Lý do thứ hai là nén theo cột. [click] Lý do thứ ba là thống kê min max cho mỗi nhóm dòng, để bỏ qua phần không khớp.",
        "[click] Còn file nhỏ: Stream Analytics ghi khoảng 57 file mỗi giờ. Nhóm thử gộp bằng CETAS trên một giờ dữ liệu: còn 16 file, giảm 71.9% số file, và dung lượng từ 29.44 xuống 10.54 MiB, giảm 64.2%. Cách này chưa đưa vào luồng chạy."]),
    25: ("Laptop hay cloud", [
        "Cuối phần này là câu hỏi laptop hay cloud, và một sự thật không dễ nghe.",
        "[click] Ở 1.2 GB, laptop nhanh hơn Synapse serverless. Laptop một, bộ vi xử lý 32 luồng, chạy trong 0.56 giây; chỉ cho dùng một luồng thì 7.11 giây, bốn luồng 1.66 giây. Laptop hai khoảng 2.37 giây. [click] Synapse serverless 86.6 giây, còn lần đầu, lúc khởi động, là 102.3 giây. Laptop hai nhanh hơn khoảng 36 lần. Có thể do phép đếm khác nhau buộc Synapse chuyển dữ liệu giữa các node, nhóm chưa kiểm chứng.",
        "[click] Cloud thắng ở chỗ khác: chạy liên tục, nhiều người đọc cùng lúc, và mỗi lần tổng hợp cả tháng khoảng 0.011 USD. Cả tháng phát lại khoảng 43 GB JSON, vượt RAM một máy, nhóm chưa chạy cỡ đó.",
        "Chuyển: Mình xin chuyển sang phần người dùng nhìn thấy kết quả, Tuấn sẽ trình bày Power BI."]),
    35: ("Báo cáo bốn trang", [
        "Phần lịch sử là báo cáo bốn trang. Mỗi trang trả lời một nhóm câu hỏi của một nhóm người, và mình sẽ đi qua từng trang.",
        "Dữ liệu đọc từ lớp gold ở Synapse, thêm bảng cảnh báo từ Azure SQL cho trang cuối. Có bộ lọc thời gian, sàn, danh mục dùng chung giữa các trang.",
        "Về điều hướng: ở chân mọi trang có hàng nút một đến bốn để chuyển trang, bạn thấy hàng nút đó ở góc dưới mỗi ảnh nhỏ; ảnh bên phải là hàng nút phóng to trên bản điện thoại."]),
    40.5: ("Mobile", [
        "Báo cáo cũng xem được trên điện thoại: Tuấn làm bố cục riêng cho điện thoại và thử trên điện thoại thật.",
        "[click] Ảnh đầu là trang một: bốn thẻ KPI xếp dọc, dễ đọc bằng một tay. [click] Ảnh thứ hai là phần dưới của trang một: bộ lọc thời gian, danh mục, sàn, và hàng nút một đến bốn để chuyển trang. [click] Ảnh thứ ba là bản đồ GMV theo tỉnh ở trang ba, ảnh thứ tư là trang bốn với các thẻ gian lận và danh sách cảnh báo.",
        "[click] Cả bốn trang xem được trên điện thoại. [click] Có hàng nút chuyển trang ngay trên điện thoại. [click] Và bộ lọc dùng chung giống bản máy tính. Ảnh chụp ngày 23/11."]),
    43.5: ("Quota và giới hạn", [
        "Cuối phần chi phí là các giới hạn nhóm đã chạm hoặc phải tính tới.",
        "[click] Event Hubs một đơn vị: vào 1 MB mỗi giây hoặc 1,000 event, ra 2 MB hoặc 4,096 event; nên nhóm phát lại tối đa gấp 4. [click] Stream Analytics: tối đa 5 người đọc mỗi partition mỗi consumer group; nên query đọc một lần rồi chia nhánh. [click] Gói SQL miễn phí: 100,000 vCore-giây và 32 GB mỗi tháng; nên Grafana chỉ bật khi cần.",
        "[click] Telegram nhận tối đa 20 tin mỗi phút mỗi nhóm; Function gộp tin. [click] Tài khoản sinh viên chỉ cho năm region, và cấu hình chặn sẵn. [click] Power BI Pro dùng thử đến khoảng 18/12/2026, nên phải demo trước. [click] Cuối cùng là ngân sách 30 USD mỗi tháng, cảnh báo ở 50, 80 và 100%."]),
    47.5: ("Tài liệu tham khảo", [
        "Slide này chỉ lướt qua: danh sách tài liệu ngoài nhóm đã dùng, gồm bộ dữ liệu REES46 và các trang Microsoft Learn về Event Hubs, Stream Analytics, Synapse, Azure SQL, cùng tài liệu Telegram Bots. Nếu thầy cần nguồn của số nào, nhóm tra được ở báo cáo."]),
}

# whole-text overrides to make [click] counts match the slide animations
RAW_NEW.update({
    16: ("Event Hubs", [
        "Event Hubs là cửa vào của hệ thống: nó nhận event từ producer và giữ để Stream Analytics đọc.",
        "[click] Hub tên events có 4 partition. Stream Analytics đọc qua một consumer group riêng. [click] Về quyền, nhóm tách thành hai policy: một policy chỉ gửi được, một policy chỉ nghe được. Producer bị lộ khóa thì kẻ xấu chỉ gửi thêm được, không đọc được dữ liệu.",
        "[click] Producer gửi kèm key là mã người dùng, nên cùng một người luôn vào cùng một partition và giữ được thứ tự của riêng họ. [click] 4 partition cho phép đọc song song, và cố định từ lúc dựng. [click] Cấu hình dùng 1 đơn vị thông lượng, giữ dữ liệu 1 ngày, nhận kịp hoàn toàn khoảng 1,000 event mỗi giây."]),
    21: ("Event time", [
        "Đây là lỗi dễ gây hại nhất của xử lý luồng, vì không có lỗi nào báo ra, chỉ có số sai.",
        "[click] Có hai cách tính: theo giờ xảy ra, hoặc theo giờ đến. [click] Một event xảy ra cuối phút N nhưng đến muộn sang phút N cộng 1. Tính theo giờ xảy ra thì nó vào đúng phút N, mũi tên xanh. [click] Tính theo giờ đến thì nó bị đếm sang phút N cộng 1, mũi tên đỏ, và không có lỗi nào báo ra.",
        "[click] Có một cái bẫy: event trễ hơn mức chờ 60 giây sẽ bị Stream Analytics đổi dấu thời gian, tức rơi vào phút khác mà không báo gì. Nên mức chờ phải lớn hơn độ trễ lớn nhất mình muốn tính đúng.",
        "[click] Kết quả lần chạy 17/11: KPI khớp dữ liệu gốc 16 trên 16 phút, không event nào bị dời phút. Cần nói thật: 5% event bị gửi trễ cố ý chỉ trễ 50 giây, dưới mức chờ 60 giây, nên con số 0 là kết quả mong đợi chứ chưa phải thử thách cái bẫy. [click] Đánh đổi là số liệu hiện sau một đến ba phút."]),
    24: ("Star schema", [
        "[click] Lớp gold là một star schema: bảng sự kiện ở giữa, mỗi dòng là một event, xung quanh là năm bảng chiều: ngày theo giờ, sản phẩm, sàn, tỉnh và thanh toán.",
        "[click] Có ba kỹ thuật đáng nói. Thứ nhất, hàm filepath lấy cột partition từ đường dẫn file. [click] Thứ hai, vì lớp silver bỏ trùng bằng ROW_NUMBER nên Synapse không bỏ qua được các partition thừa; nhóm lọc partition trên bảng thô trước, rồi mới bỏ trùng. [click] Thứ ba, tất cả chỉ là view, nên mỗi truy vấn tính tiền theo dữ liệu quét, khoảng 6 USD cho một terabyte."]),
    36: ("Trang 1: Tổng quan", [
        "Trang một là tổng quan: bốn thẻ KPI, gồm tổng GMV, số đơn, giá trị trung bình mỗi đơn và tỷ lệ chuyển đổi, cùng biểu đồ GMV theo ngày và theo sàn.",
        "[click] Là gì: các con số chính của cả đợt chạy. [click] Người xem chính là giám đốc và bộ phận kinh doanh. [click] Câu hỏi: bán được bao nhiêu, ngày nào, ở sàn nào. [click] Insight: GMV tăng mạnh theo các ngày, ngày cuối cao nhất; và Shopee dẫn đầu rõ rệt ở biểu đồ theo sàn, khoảng 37 trên 59 tỷ, nhưng biểu đồ này nằm ngoài khung phóng to của ảnh."]),
    37: ("Trang 2: Sản phẩm", [
        "Trang hai trả lời tiền đến từ đâu: cơ cấu GMV theo danh mục, top 10 thương hiệu và top 10 sản phẩm.",
        "[click] Là gì: GMV chia theo danh mục, thương hiệu, sản phẩm. [click] Người xem là kinh doanh và người phụ trách ngành hàng. [click] Câu hỏi: tiền đến từ ngành hàng và thương hiệu nào. [click] Insight: danh mục electronics chiếm khoảng 30.7 tỷ, rất hợp với một thương hiệu điện tử. Apple dẫn đầu khoảng 20 tỷ, hơn gấp đôi Samsung khoảng 8 tỷ. Có một nhóm chưa phân loại vì dữ liệu gốc thiếu khoảng một phần ba mã danh mục; nhóm giữ lại và hiển thị là chưa phân loại."]),
    38: ("Trang 3: Sàn và tỉnh", [
        "Trang ba cho thấy theo địa lý: bản đồ GMV theo tỉnh và bảng GMV theo sàn và theo miền, trong giai đoạn 15 đến 21/11.",
        "[click] Là gì: bản đồ và bảng theo sàn, miền. [click] Người xem là quản lý từng sàn và từng miền, đúng những người sau này bị giới hạn quyền xem. [click] Câu hỏi: vùng nào, sàn nào đang bán tốt. [click] Insight: các chấm tròn tập trung quanh Hà Nội và Thành phố Hồ Chí Minh; theo bảng, miền Nam khoảng 15.9 tỷ, miền Bắc 14.7 tỷ, miền Trung 11.4 tỷ, nên không vùng nào bị bỏ quên."]),
    39: ("Trang 4: Gian lận và sự cố", [
        "Trang bốn là trang nhóm tâm đắc nhất: nó đặt nhãn gian lận thật cạnh kết quả cảnh báo của bốn luật.",
        "[click] Là gì: các thẻ gian lận, danh sách cảnh báo, và biểu đồ so nhãn với cảnh báo. [click] Người xem là đội vận hành và người chấm điểm luật. [click] Câu hỏi: luật có bắt đúng chỗ có gian lận không. [click] Insight: 87 đơn gắn cờ gian lận, chiếm 1.50%, và 69 cảnh báo. Biểu đồ so hai cột khác đơn vị: đơn gian lận theo nhãn và số đối tượng bị cảnh báo, nên đây không phải tỉ lệ bắt; ảnh chụp trước lần sửa cách đếm đơn, nên số đơn trên biểu đồ cần chụp lại."]),
    40.5: ("Mobile", [
        "Báo cáo cũng xem được trên điện thoại: Tuấn làm bố cục riêng cho điện thoại và thử trên điện thoại thật.",
        "[click] Ảnh đầu là trang một: bốn thẻ KPI xếp dọc. Ảnh thứ hai là phần dưới của trang một: bộ lọc thời gian, danh mục, sàn, và hàng nút một đến bốn để chuyển trang. [click] Ảnh thứ ba là bản đồ GMV ở trang ba, ảnh thứ tư là trang bốn với các thẻ gian lận và danh sách cảnh báo.",
        "[click] Cả bốn trang xem được trên điện thoại. [click] Có hàng nút chuyển trang ngay trên điện thoại. [click] Và bộ lọc dùng chung giống bản máy tính. Ảnh chụp ngày 23/11."]),
})

PATCH = [
    (1, "Trong hai mươi phút tới, nhóm sẽ đi qua", "Trong phần trình bày tới, nhóm sẽ đi qua"),
    (34, "từ 10.515 nghìn lên 10.633 nghìn", "từ 10,515 lên 10,633 đơn"),
    (1, "[click] Bên phải là cả hành trình", "[click] Bên phải là cả hành trình"),
    (1, "Stream Analytics, rồi chia ra Azure SQL", "Stream Analytics, [click] rồi chia ra Azure SQL"),
    (7, "[click] Luồng thứ nhất:", "Luồng thứ nhất:"),
    (15, "Producer của nhóm viết bằng Python,", "[click] Producer của nhóm viết bằng Python,"),
    (15, "Lúc phát triển, nhóm chạy", "[click] Lúc phát triển, nhóm chạy"),
    (15, "Làm được vậy vì Event Hubs", "[click] Làm được vậy vì Event Hubs"),
    (15, "Làm được vậy vì Event Hubs có sẵn endpoint nói giao thức Kafka, cổng 9093, mã hóa TLS.", "Làm được vậy vì Event Hubs, bậc Standard, có sẵn endpoint nói giao thức Kafka, cổng 9093, mã hóa TLS; bậc Basic thì không có."),
]
