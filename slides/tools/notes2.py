"""Speaker script v2: slide -> (short title, [lines]). Lines are spoken ideas; [click] marks a click of the slide.
Seconds are estimated from the word count (SPEECH_RATE syllables/second); slide 45 adds the 3:01 video."""
import math

SPEECH_RATE = 2.8
VIDEO_SECONDS = 181

_RAW = {
    # ------------------------------------------------------------------ Phần 2 · Minh
    13: ("Nguồn dữ liệu", [
        "Mình bắt đầu từ dữ liệu, vì hệ thống tốt đến đâu cũng chỉ đúng khi dữ liệu đầu vào đúng.",
        "Nhóm dùng bộ REES46 trên Kaggle, tháng 11 năm 2019: khoảng 67 triệu rưỡi event, 3.7 triệu người dùng. Chọn đúng tháng này vì trong đó có một đợt sale thật, ngày 17/11 gấp khoảng 8 lần ngày thường, và hai khoảng đơn mua về 0, dài khoảng 38 giờ và 12 giờ trong khi lượt xem vẫn chạy.",
        "Nhóm không đoán nguyên nhân hai sự cố đó. Chỉ dùng chúng làm phép thử thật cho luật phát hiện sự cố thanh toán.",
        "Chi tiết nhỏ: biểu đồ đếm trên dữ liệu gốc, chưa bỏ dòng trùng. Có khoảng 100 nghìn dòng trùng đã được loại khi đọc, và chỉ 1.4% event là đơn mua."]),
    14: ("Dữ liệu lai", [
        "Dữ liệu thật chỉ có hành vi: xem, thêm giỏ, mua. Nó không có sàn, không có tỉnh, không có phương thức thanh toán, và quan trọng nhất là không có nhãn gian lận.",
        "[click] Nên nhóm làm dữ liệu lai. Phần thật là hành vi mua. [click] Phần giả lập gồm sàn, 34 tỉnh phân theo dân số, thanh toán, thiết bị, và có seed cố định nên chạy lại ra đúng kết quả cũ. [click] Phần thứ ba là gian lận chèn vào, gắn nhãn.",
        "Nhìn đoạn JSON bên phải: chữ trắng là trường lấy từ dữ liệu thật, chữ xanh là trường giả lập, hai trường cuối là nhãn. Có nhãn thì mới tính được precision và recall, đó là lý do cả hệ thống đánh giá được bằng số."]),
    15: ("Kafka API", [
        "Producer của nhóm viết bằng Python, dùng thư viện confluent-kafka. Điểm hay là nó chạy được ở hai nơi mà không sửa code.",
        "Lúc phát triển, nhóm chạy Kafka 3.9 trong Docker, kèm Kafka UI để nhìn từng partition. Lên cloud thì chỉ đổi file cấu hình: địa chỉ broker và giao thức bảo mật từ PLAINTEXT sang SASL_SSL.",
        "Làm được vậy vì Event Hubs có sẵn endpoint nói giao thức Kafka, cổng 9093, mã hóa TLS. Nhờ thế nhóm phát triển và kiểm thử ở máy mình, không tốn tiền cloud, rồi mới đưa lên Azure.",
        "Chuỗi kết nối không bao giờ nằm trong Git, nó chỉ ở file env của từng người."]),
    16: ("Event Hubs", [
        "Event Hubs là cửa vào của hệ thống: nó nhận event từ producer và giữ để Stream Analytics đọc.",
        "[click] Hub tên events có 4 partition, cố định từ lúc dựng. Producer gửi kèm key là mã người dùng, nên cùng một người luôn vào cùng một partition và giữ được thứ tự của riêng họ. Điều này quan trọng cho luật bot, vì luật đếm đơn theo từng người.",
        "[click] Về quyền, nhóm tách thành hai policy: producer-send chỉ gửi, asa-listen chỉ nghe. Producer bị lộ khóa thì kẻ xấu chỉ gửi thêm được, không đọc được dữ liệu.",
        "[click] Cấu hình dùng 1 đơn vị thông lượng, giữ dữ liệu 1 ngày. Stream Analytics đọc qua consumer group tên asa."]),
    17: ("Vì sao ×4", [
        "Nhóm phát lại dữ liệu nhanh gấp 4 lần thật. Câu hỏi là vì sao không nhanh hơn.",
        "[click] Đỉnh dữ liệu gốc là 243 event mỗi giây. Nhân 4 được khoảng 970, vẫn dưới mức 1,000 mà một đơn vị Event Hubs nhận kịp hoàn toàn. Nhóm đo thật: đến 1,000 thì trễ lịch bằng 0 và không lỗi.",
        "[click] Vượt qua đó, tốc độ dừng quanh 1,500, và có lúc vọt lên 2,266 trong khoảng một phút rồi quay về. [click] Producer gửi được khoảng 37,500 event mỗi giây nên không phải chỗ nghẽn.",
        "[click] Giới hạn thật là dung lượng: một đơn vị cho 1 MB mỗi giây, event của nhóm khoảng 637 byte, tức khoảng 1,570 event, khớp mức dừng đo được. [click] Chỉ số bị từ chối luôn bằng 0, vì Event Hubs làm chậm việc trả lời thay vì từ chối. Muốn thấy nghẽn phải nhìn tốc độ và độ trễ lịch.",
        "Chuyển: Dữ liệu đã chảy vào. Thắng sẽ trình bày cách biến nó thành KPI và cảnh báo."]),
    # ------------------------------------------------------------------ Phần 3 · Thắng
    18: ("Stream Analytics: vì sao chọn", [
        "Stream Analytics là bộ xử lý luồng của nhóm, một dịch vụ do Azure vận hành.",
        "[click] Vì sao chọn: thầy yêu cầu, và nó viết bằng SQL, nên toàn bộ logic là một file query nằm trong Git. Nó có sẵn event time, các loại cửa sổ, JOIN với bảng tham chiếu và cả hàm học máy phát hiện bất thường, nhóm không phải tự viết.",
        "[click] Làm gì: một job duy nhất tính KPI mỗi phút theo sàn và tỉnh, chạy 4 luật, đo độ trễ, và ghi ra 7 nơi.",
        "[click] Khả năng: buổi chạy 22/11 gần nửa triệu event, khoảng 300 event mỗi giây, lỗi đầu ra bằng 0.",
        "[click] Giới hạn cũng cần nói thẳng: nó tính tiền khi đang chạy, khoảng 0.155 USD mỗi giờ, dù có event hay không. Mỗi partition chỉ có tối đa 5 người đọc. Và vì cố ý chờ event trễ nên KPI chậm một đến ba phút."]),
    19: ("Một query bảy đầu ra", [
        "Đây là query thật của nhóm, đã rút gọn. Phần đầu là một bảng tạm tên ev: đọc Event Hubs đúng một lần, và đánh dấu thời gian theo event time.",
        "Vì sao chỉ đọc một lần? Mỗi lần viết FROM events là một người đọc, mà Event Hubs cho tối đa 5 người đọc mỗi partition và consumer group. Đọc một lần rồi chia nhánh thì không bao giờ chạm giới hạn đó.",
        "Từ bảng ev, query tách ra KPI, các luật và đo độ trễ. [click] Một đầu ra đi Power BI. [click] Hai đầu ra ghi vào data lake, gồm event thô và KPI. [click] Ba đầu ra vào Azure SQL cho Grafana, gồm KPI, độ trễ và cảnh báo. [click] Và một đầu ra gọi Function để gửi Telegram.",
        "Tất cả nằm trong một file, quản lý bằng Git như code, và được Terraform nạp vào job."]),
    20: ("Bốn luật, bốn kỹ thuật", [
        "Bốn luật dùng bốn kỹ thuật khác nhau của Stream Analytics, nên đây cũng là chỗ để giới thiệu khả năng của nó.",
        "[click] Bot gom hàng: cửa sổ tumbling một phút, đếm đơn khác nhau theo từng người, trên 10 đơn thì báo. [click] Săn voucher: cửa sổ hopping 10 phút bước 1 phút, vì cửa sổ cố định sẽ cắt 6 tài khoản thành 3 cộng 3 nên lọt. [click] Sai giá: JOIN với bảng tham chiếu giá, báo khi giá thấp hơn tham chiếu quá 50%.",
        "[click] Sự cố thanh toán: dùng hàm có sẵn phát hiện bất thường, chế độ giảm, kèm LAG để chặn 10 phút khởi động.",
        "Kết quả trên kịch bản chèn có nhãn: ba luật đầu đạt precision và recall 100%, trên mẫu nhỏ: 3 người dùng bot, 2 thiết bị, 3 sản phẩm. Nói thẳng hạn chế của luật 4: nó bắt được sự cố thật khi đơn về 0, nhưng không bắt được sự cố giả lập chỉ giảm 40%. Nhóm chưa thử hạ ngưỡng, đây là việc còn mở."]),
    21: ("Event time", [
        "Đây là lỗi nguy hiểm nhất của xử lý luồng, vì không có lỗi nào báo ra, chỉ có số sai.",
        "[click] Mạng chậm thì event đến muộn. Nếu tính theo giờ đến, đơn xảy ra cuối phút N lại bị đếm vào phút N cộng 1. Nhóm tính theo giờ xảy ra, và chờ event trễ tối đa 60 giây.",
        "[click] Có một cái bẫy: event trễ hơn mức chờ sẽ bị Stream Analytics đổi dấu thời gian, tức rơi vào phút khác mà không báo gì. Nên mức chờ phải lớn hơn độ trễ lớn nhất mình muốn tính đúng.",
        "[click] Kết quả: trong lần chạy 17/11, KPI khớp dữ liệu gốc 16 trên 16 phút, không event nào bị dời phút, dù 5% event bị cố ý gửi trễ. [click] Đánh đổi là số liệu hiện sau một đến ba phút."]),
    22: ("Ba lần sửa", [
        "Sau buổi chạy 22/11, nhóm tìm ra ba lỗi của luật, và nguyên tắc là sửa theo đúng định nghĩa, không chỉnh ngưỡng cho khớp dữ liệu test.",
        "[click] Săn voucher: cửa sổ cố định cắt 6 tài khoản thành 3 cộng 3 nên lọt; đổi sang cửa sổ trượt, recall từ 50% lên 100%. [click] Sai giá nghĩa là bán lỗ, nên giá cao hơn tham chiếu không phải lỗi; chỉ báo giá thấp, precision từ 60% lên 100%. [click] Sự cố thanh toán: chỉ bắt chiều giảm, hết báo nhầm lúc đơn tăng lại sau sự cố."]),
    23: ("Bronze, silver, gold", [
        "Phần lưu trữ theo kiến trúc ba lớp mà người làm dữ liệu hay gọi là medallion.",
        "[click] Lớp bronze là file thô: Stream Analytics ghi Parquet nguyên trạng vào data lake, chia thư mục theo năm, tháng, ngày, giờ. [click] Lớp silver là view của Synapse serverless: ép kiểu, lấy cột partition từ đường dẫn file, bỏ dòng hỏng, bỏ trùng theo mã event. [click] Lớp gold là star schema cho báo cáo, Power BI đọc lớp này.",
        "Cái hay là silver và gold chỉ là view, không copy dữ liệu. Synapse serverless không có máy chủ riêng, tính tiền theo lượng dữ liệu quét, nên khi không dùng thì gần như không tốn gì.",
        "[click] Đường dẫn ở dưới là thật, và cũng là thứ cho phép truy vấn chỉ đọc đúng giờ cần."]),
    24: ("Star schema", [
        "Lớp gold là một star schema: bảng sự kiện fact_events ở giữa, mỗi dòng là một event, xung quanh là năm bảng chiều: ngày theo giờ, sản phẩm, sàn, tỉnh và thanh toán.",
        "[click] Có ba kỹ thuật đáng nói. Thứ nhất, hàm filepath lấy cột partition từ đường dẫn file. [click] Thứ hai, vì lớp silver bỏ trùng bằng ROW_NUMBER nên Synapse không bỏ qua được các partition thừa; nhóm lọc partition trên bảng thô trước, rồi mới bỏ trùng. [click] Thứ ba, tất cả chỉ là view, nên mỗi truy vấn tính tiền theo dữ liệu quét, khoảng 6 USD cho một terabyte."]),
    25: ("Parquet và benchmark", [
        "Cuối phần này là hai con số về hiệu năng, và một sự thật không dễ nghe.",
        "[click] Cùng một truy vấn trên cả tháng dữ liệu, đo bằng DuckDB: định dạng Parquet mất 0.96 giây, CSV nén mất 59.7 giây. Đó là lý do nhóm lưu Parquet.",
        "[click] Về gộp file: Stream Analytics ghi khoảng 57 file nhỏ mỗi giờ. Nhóm thử gộp bằng một lệnh CETAS trên một giờ dữ liệu, số file giảm 72%, dung lượng giảm 64%. Cách này chưa đưa vào luồng chạy.",
        "[click] Còn câu hỏi laptop hay cloud: ở 1.2 GB, laptop nhanh hơn Synapse serverless, Laptop hai nhanh hơn khoảng 36 lần, Laptop một còn nhanh hơn nữa. Có thể do phép đếm khác nhau buộc Synapse chuyển dữ liệu giữa các node, nhóm chưa kiểm chứng. Cloud thắng ở chỗ khác: chạy liên tục, nhiều người đọc cùng lúc, khoảng 0.011 USD một lần tổng hợp cả tháng.",
        "Chuyển: Mình xin chuyển sang phần người dùng nhìn thấy kết quả, Tuấn sẽ trình bày Power BI."]),
    # ------------------------------------------------------------------ Phần 5 · Tuấn
    33: ("Power BI: nguồn dữ liệu", [
        "Power BI là nơi kinh doanh nhìn dữ liệu. Nhóm dùng nó theo hai cách, từ ba nguồn.",
        "[click] Nguồn thứ nhất là streaming dataset, bảng kpi_1min do Stream Analytics đẩy sang mỗi phút. [click] Nó nuôi dashboard real-time. [click] Hai nguồn còn lại là lớp gold ở Synapse và bảng cảnh báo trong Azure SQL. [click] Chúng nuôi báo cáo lịch sử bốn trang. [click] Cả hai được chia sẻ qua Power BI App, có phân quyền theo vai trò và có bố cục điện thoại.",
        "Lưu ý giờ trong dữ liệu là UTC, giờ Việt Nam bằng UTC cộng 7."]),
    34: ("Dashboard real-time", [
        "Đây là dashboard real-time, dùng cho bộ phận kinh doanh lúc sale đang chạy.",
        "[click] Nó có bốn tile: tổng số đơn, tổng GMV, GMV theo sàn và số đơn theo phút. [click] Người xem là bộ phận kinh doanh. [click] Câu hỏi họ cần trả lời là sale đang chạy thế nào ngay lúc này. [click] Trong ảnh, khi producer chạy, tổng đơn tăng từ 10.515 nghìn lên 10.633 nghìn mà không cần bấm làm mới.",
        "Một kỹ thuật: tile streaming gốc chỉ hiện dòng mới nhất nên không cộng dồn được. Nhóm dựng báo cáo trên chính dataset đó, có phép tính tổng, rồi ghim các tile lên dashboard.",
        "[click] Lưu ý quan trọng: Microsoft đã thông báo ngừng tính năng real-time streaming từ 31/10/2027. Dùng cho đồ án thì được, triển khai lâu dài phải đổi giải pháp."]),
    35: ("Báo cáo bốn trang", [
        "Phần lịch sử là báo cáo bốn trang. Mỗi trang trả lời một nhóm câu hỏi của một nhóm người, và mình sẽ đi qua từng trang.",
        "Dữ liệu đọc từ lớp gold ở Synapse, thêm bảng cảnh báo từ Azure SQL cho trang cuối. Có nút điều hướng giữa các trang và bộ lọc thời gian, sàn, danh mục dùng chung."]),
    36: ("Trang 1: Tổng quan", [
        "Trang một là tổng quan: bốn thẻ KPI, gồm tổng GMV, số đơn, giá trị trung bình mỗi đơn và tỷ lệ chuyển đổi, cùng biểu đồ GMV theo ngày và theo sàn.",
        "[click] Người xem chính là giám đốc và bộ phận kinh doanh. Câu hỏi: bán được bao nhiêu, ngày nào, ở sàn nào. [click] Insight từ dữ liệu: Shopee chiếm khoảng 60% GMV, khoảng 36 trên 59 tỷ, Lazada và Tiki chia phần còn lại. Các cột ngày cao nhất là những ngày nhóm chạy nhiều event nhất."]),
    37: ("Trang 2: Sản phẩm", [
        "Trang hai trả lời tiền đến từ đâu: cơ cấu GMV theo danh mục, top 10 thương hiệu và top 10 sản phẩm.",
        "[click] Người xem là kinh doanh và người phụ trách ngành hàng. [click] Insight: danh mục electronics chiếm khoảng 30.7 tỷ, rất hợp với một thương hiệu điện tử. Apple dẫn đầu khoảng 20 tỷ, gấp hơn hai lần Samsung khoảng 8 tỷ. Có một nhóm chưa phân loại, vì dữ liệu gốc thiếu khoảng một phần ba mã danh mục; nhóm giữ lại và hiển thị là chưa phân loại chứ không loại bỏ."]),
    38: ("Trang 3: Sàn và tỉnh", [
        "Trang ba cho thấy theo địa lý: bản đồ GMV theo tỉnh và bảng GMV theo sàn và theo miền.",
        "[click] Người xem là quản lý từng sàn và quản lý từng miền, đúng những người sau này bị giới hạn quyền xem. [click] Insight: miền Nam cao nhất khoảng 15.9 tỷ, miền Bắc 14.7 tỷ, miền Trung 11.4 tỷ, nên không có vùng nào bị bỏ quên. Các chấm tròn trên bản đồ tập trung ở hai đầu đất nước, quanh Hà Nội và Thành phố Hồ Chí Minh."]),
    39: ("Trang 4: Gian lận và sự cố", [
        "Trang bốn là trang nhóm tâm đắc nhất: nó đặt nhãn gian lận thật cạnh kết quả cảnh báo của bốn luật.",
        "[click] Phía trên là các thẻ: 87 đơn gắn cờ gian lận, chiếm 1.50%, 69 cảnh báo và số event đến trễ. [click] Người xem là đội vận hành và người chấm điểm luật. Câu hỏi: luật có bắt đúng chỗ có gian lận không.",
        "[click] Biểu đồ so sánh hai cột cho mỗi luật: đơn gian lận theo nhãn, và số đối tượng bị cảnh báo. Hai số khác đơn vị nên đây không phải tỉ lệ bắt. Ví dụ bot: khoảng 120 đơn gian lận nhưng chỉ do 3 người dùng bot gây ra, và cả 3 đều bị cảnh báo."]),
    40: ("RLS và Power BI App", [
        "Yêu cầu thứ ba của đề tài là phân quyền: mỗi người chỉ xem phần của mình.",
        "[click] Nhóm tạo sáu vai trò: ba sàn Shopee, Lazada, Tiki và ba miền Bắc, Trung, Nam. [click] Ảnh bên trái là báo cáo khi xem với vai trò Shopee, chỉ còn đúng dữ liệu của Shopee. Nhóm thử bằng tài khoản thật: Thắng thuộc vai trò Shopee, Minh thuộc vai trò Tiki.",
        "[click] Báo cáo được chia sẻ qua Power BI App, có bố cục riêng cho điện thoại. [click] Nhưng có một hạn chế: phân quyền theo hàng chỉ áp dụng cho người xem, còn quản trị viên vẫn thấy hết; và bảng cảnh báo chưa có cột sàn nên trang bốn chưa lọc theo sàn được."]),
}


from notes2b import RAW_EXTRA

_RAW.update(RAW_EXTRA)
from notes2c import RAW_NEW

_RAW.update(RAW_NEW)
from notes2c import PATCH

for _n, _a, _b in PATCH:
    _t, _ls = _RAW[_n]
    _joined = "\u0001".join(_ls)
    assert _a in _joined, (_n, _a)
    _RAW[_n] = (_t, _joined.replace(_a, _b, 1).split("\u0001"))


def _secs(n, lines):
    words = len(" ".join(lines).split())
    return math.ceil(words / SPEECH_RATE) + (VIDEO_SECONDS if n == 45 else 0)


NOTES = {n: {"title": t, "secs": _secs(n, ls), "lines": ls, "text": "\n".join(ls)} for n, (t, ls) in _RAW.items()}
