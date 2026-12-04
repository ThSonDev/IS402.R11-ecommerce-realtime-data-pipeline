"""Speaker script v2, parts 1, 4 and 6 (Sơn). Merged into notes2._RAW."""

RAW_EXTRA = {
    1: ("Bìa", [
        "Chào thầy và các bạn. Nhóm em xin trình bày đề tài: trung tâm giám sát Mega Sale real-time cho một thương hiệu điện tử bán trên nhiều sàn.",
        "[click] Bên phải là cả hành trình của một event trong hệ thống, từ producer qua Event Hubs, Stream Analytics, rồi chia ra Azure SQL, Data Lake, Function và Power BI. Trong hai mươi phút tới, nhóm sẽ đi qua từng chặng đó. Em là Sơn, em mở đầu và kết thúc, cùng với các bạn Minh, Thắng và Tuấn."]),
    2: ("Một buổi tối bình thường", [
        "Mình bắt đầu bằng một chuyện có thật, không dựng. Tối 14/11/2019, đúng giai đoạn chuẩn bị sale lớn.",
        "Đường trên là lượt xem mỗi phút, vẫn vài nghìn. Đường dưới là đơn mua mỗi phút, từ 18:10 về đúng 0 và nằm im như vậy khoảng 38 giờ.",
        "Nếu một cửa hàng chỉ xem báo cáo cuối ngày thì sáng hôm sau mới biết. Câu hỏi của cả đồ án nằm ở đây: làm sao biết trong vài phút?"]),
    3: ("Bốn rủi ro", [
        "Để đặt bài toán, nhóm giả định một thương hiệu đồ điện tử bán cùng lúc trên Shopee, Lazada và Tiki. Lưu ý đây là bối cảnh giả định; hành vi mua là dữ liệu thật, còn sàn, tỉnh và gian lận là giả lập có nhãn.",
        "Mega Sale lượng đơn gấp nhiều lần ngày thường, nên có bốn rủi ro gây thiệt hại tính theo phút.",
        "[click] Bot gom hàng: một tài khoản đặt hàng loạt, khách thật hết hàng để mua. [click] Săn voucher: một thiết bị tạo nhiều tài khoản mới để dùng lại mã, mất tiền khuyến mãi. [click] Sai giá: sản phẩm bị đăng giá thấp bất thường, bán lỗ từng đơn. [click] Sự cố thanh toán: đơn đột ngột về 0, mất doanh thu từng phút, đúng cái mình vừa xem ở slide trước."]),
    4: ("Ai cần gì", [
        "Đi từ người dùng ra yêu cầu. Mỗi nhóm có một câu hỏi riêng, và hệ thống phải trả lời được cả ba.",
        "[click] Đội vận hành cần cảnh báo trong vài phút, gửi thẳng tới điện thoại. [click] Bộ phận kinh doanh cần doanh thu và số đơn theo sàn, theo tỉnh, cập nhật liên tục, tức là real-time. [click] Quản lý từng sàn hay từng miền chỉ được xem số liệu của mình, tức là phân quyền."]),
    5: ("Mục tiêu và phạm vi", [
        "Nhóm chọn ít luật nhưng đo được từng luật bằng số, thay vì nhiều luật mà không biết đúng hay sai.",
        "Làm KPI theo phút và đúng bốn luật. Không làm boom hàng COD và không thêm luật ngoài bốn luật.",
        "[click] Thước đo thứ nhất là precision và recall, đo trên dữ liệu có nhãn. [click] Thứ hai là độ trễ, từ lúc có event đến lúc có cảnh báo. [click] Thứ ba là chi phí cloud thật, lấy từ Cost Management chứ không ước tính. [click] Nói theo cách phân loại của môn học: đây là bài toán thu thập, xử lý luồng, lưu trữ và trực quan; dữ liệu là một dataset thật, REES46, được phát lại thành luồng event."]),
    6: ("Kiến trúc toàn cảnh", [
        "Đây là kiến trúc do chính nhóm vẽ bằng draw.io. Nhìn từ xa có ba luồng dữ liệu và một lớp điều khiển, mình sẽ phóng to từng phần.",
        "Màu xanh dương là luồng real-time. Màu cam là luồng vận hành và cảnh báo. Màu xanh lá là luồng lịch sử. Nét đứt màu tím phía trên là điều khiển: Git, GitHub Actions, Terraform và Entra ID.",
        "Số từ một đến mười ba là thứ tự dữ liệu đi, chữ A đến E là các mối quan hệ điều khiển. Sơ đồ đầy đủ nằm trong docs của repo."]),
    7: ("Luồng real-time", [
        "[click] Luồng thứ nhất: producer Python đọc file Parquet của bộ REES46, làm giàu dữ liệu, rồi gửi từng event bằng giao thức Kafka vào Event Hubs. Stream Analytics đọc từ đó qua consumer group.",
        "Từ lúc gửi đến lúc Stream Analytics xử lý chỉ khoảng một phần tư giây, nhưng KPI lên Power BI sau một đến ba phút. Khoảng chờ đó là cố ý, mình sẽ giải thích ở slide sau.",
        "Dữ liệu tham chiếu gồm bảng giá 189 nghìn sản phẩm và danh sách 34 tỉnh nằm ở container reference, Terraform nạp từ Git, để luật sai giá có cái so sánh."]),
    8: ("Luồng vận hành", [
        "Từ Stream Analytics, kết quả rẽ thành ba hướng. Hướng đầu là Power BI streaming cho dashboard real-time.",
        "Hướng thứ hai là Azure SQL, từ đó Grafana chạy trên máy cá nhân đọc ra cho đội vận hành. Hướng thứ ba là Azure Function, gộp các cảnh báo rồi gọi Telegram tới nhóm on-call.",
        "Hai đường cảnh báo này có phân việc rõ: cảnh báo gian lận chỉ đi qua Function tới Telegram. Grafana chỉ hiển thị bảng cảnh báo, và chỉ có đúng một alert riêng về độ trễ, để hai bên không gửi trùng tin."]),
    9: ("Luồng lịch sử", [
        "Song song, Stream Analytics ghi toàn bộ event thô và KPI vào Data Lake dạng Parquet, chia theo năm, tháng, ngày, giờ.",
        "Synapse serverless đọc các file này, dựng view sạch rồi star schema. Power BI đọc lớp cuối cho báo cáo lịch sử bốn trang, có phân quyền theo sàn và theo miền, chia sẻ qua Power BI App.",
        "Cái hay của luồng này là rẻ: serverless chỉ tính tiền theo lượng dữ liệu quét, nên khi không ai xem thì gần như không tốn gì."]),
    10: ("Điều khiển", [
        "Phần tím phía trên là cách nhóm vận hành hệ thống. Mọi thứ là code nằm trong Git: Terraform, query Stream Analytics, SQL, dashboard Grafana, cả báo cáo Power BI ở dạng PBIP.",
        "GitHub Actions chạy Terraform để dựng toàn bộ tài nguyên trong một resource group. Điểm đáng nói là đăng nhập: Actions xin token từ Entra ID bằng federated credential, nên CI không giữ client secret nào.",
        "Lưu ý cho chính xác: chữ không secret chỉ áp dụng cho CI. Event Hubs vẫn dùng SAS tách quyền, mình sẽ nói ở phần bảo mật. Phần này Sơn sẽ nói kỹ hơn ở cuối."]),
    11: ("Đường đi của một event", [
        "[click] Producer gửi event tới Event Hubs mất khoảng 120 mili giây. [click] Từ Event Hubs tới Stream Analytics khoảng 130 mili giây. Cộng lại khoảng một phần tư giây, hai chặng này đo riêng rồi cộng, không phải một lần đo đầu cuối.",
        "[click] Phần dài nhất là cố ý: Stream Analytics chờ đóng cửa sổ một phút, và chờ thêm event đến trễ tối đa 60 giây, nên KPI hiện sau một đến ba phút. Chậm một chút để số đúng, Thắng sẽ giải thích.",
        "[click] Cảnh báo tới Telegram: trong buổi quay demo, cảnh báo bot tới sau khoảng một phút kể từ lúc kịch bản bắt đầu, và cảnh báo sự cố thanh toán tới sau khoảng hai phút kể từ lúc đơn mua dừng, từ 04:20:48 tới 04:23."]),
    12: ("Bản đồ công nghệ", [
        "Mỗi chặng của luồng dùng một dịch vụ được quản lý sẵn, và mỗi lựa chọn có lý do. Nhóm không dùng máy ảo, Kubernetes hay Databricks, nên không phải cài hay vá máy chủ.",
        "[click] Nhận dữ liệu: Event Hubs vì nói được giao thức Kafka, tách quyền gửi và nghe. [click] Xử lý: Stream Analytics vì viết bằng SQL, có sẵn event time và hàm học máy. [click] Lưu: Data Lake và Synapse serverless vì Parquet rẻ và serverless tính tiền theo lượng quét. [click] Hiển thị: Power BI cho kinh doanh, Grafana cho vận hành. [click] Cảnh báo: Functions tính tiền theo lần chạy, Telegram nhận trên điện thoại. [click] Hạ tầng: Terraform và GitHub Actions để mọi thứ là code.",
        "Grafana là phần duy nhất không chạy trên cloud, nó chạy trên máy cá nhân của Sơn. Chuyển: Hệ thống tốt đến đâu cũng phụ thuộc dữ liệu đầu vào. Minh sẽ trình bày phần dữ liệu."]),
    # ------------------------------------------------------------------ Phần 4
    26: ("Grafana và Power BI", [
        "Sau khi dữ liệu được xử lý, có hai dashboard cho hai nhóm người khác nhau. Mình nói về vận hành trước, Tuấn sẽ nói về kinh doanh.",
        "[click] Ai xem: Grafana là của đội trực sale, Power BI là của kinh doanh, quản lý sàn và quản lý miền. [click] Nguồn: Grafana đọc Azure SQL, Power BI đọc Synapse gold cộng dataset streaming. [click] Về độ tươi, hai bên đều theo phút vì Stream Analytics gom cửa sổ một phút; Grafana tự làm mới trang mỗi 5 giây nhưng số liệu vẫn là theo phút. Lịch sử thì theo lô.",
        "[click] Cảnh báo: Grafana có đúng một alert về độ trễ. [click] Phân quyền: Grafana là một tài khoản trên máy cá nhân; Power BI có RLS sáu vai trò. Vì vậy so sánh đúng là theo mục đích, vận hành và kinh doanh, chứ không phải bên nào nhanh hơn."]),
    27: ("Grafana war room", [
        "Đây là war room của Grafana, ảnh cắt từ video quay hôm nay. Mình sẽ đi qua từng panel: nó là gì, ai xem, trả lời câu hỏi nào, và cho thấy điều gì.",
        "[click] Về kỹ thuật: Grafana là phần mềm mã nguồn mở, chạy dạng Windows service trên máy của mình, đọc Azure SQL. [click] Data source, dashboard và contact point Telegram đều là file trong Git, Grafana nạp tự động khi khởi động. [click] Và chỉ có một alert: độ trễ pipeline lớn hơn 5,000 mili giây trong một phút.",
        "Lý do chạy Grafana theo kiểu bật khi cần: nó truy vấn SQL liên tục nên cơ sở dữ liệu miễn phí không tự ngủ được, tốn hạn mức vCore-giây trong tháng."]),
    28: ("Đơn hàng mỗi phút", [
        "Mình đi qua từng vùng của war room. Vùng đầu là bốn số lớn ở trên cùng và biểu đồ đơn hàng mỗi phút.",
        "[click] Nó cho biết tổng GMV, tổng số đơn và số đơn từng phút. [click] Người xem là đội trực sale. [click] Câu hỏi: sale đang chạy thế nào, còn đơn không. [click] Insight từ buổi quay: bình thường khoảng 100 đơn mỗi phút, có lúc vọt lên khoảng 400, rồi về 0 từ khoảng 04:22. Đó chính là kịch bản sự cố thanh toán, và cũng là lúc tin Telegram đầu tiên tới.",
        "Hai bảng cảnh báo mới nhất và trạng thái bốn luật nằm ở phần dưới của dashboard, không có trong ảnh này; mình sẽ cho thầy xem trong video."]),
    29: ("Panel phễu", [
        "Panel tiếp theo là phễu mỗi phút: số lượt xem, thêm giỏ và mua.",
        "[click] Nó đếm view, cart, purchase từng phút. [click] Người xem vẫn là đội trực sale. [click] Câu hỏi: khách còn đi hết phễu không. [click] Insight: lượt xem vẫn hơn mười nghìn mỗi phút, ngay cả khi đơn đã về 0. Trên thang này đường purchase gần như nằm sát 0, vì mua nhỏ hơn xem rất nhiều, nên phải đọc cùng biểu đồ đơn ở trên. Xem vẫn chạy mà mua dừng, đó là dấu hiệu sự cố thanh toán như tối 14/11/2019."]),
    30: ("GMV theo sàn và độ trễ", [
        "Nửa bên phải gồm hai panel: GMV mỗi phút theo sàn, và độ trễ pipeline.",
        "[click] Panel đầu cho GMV từng sàn, panel sau cho độ trễ từng chặng. [click] Người xem là đội vận hành, người giữ cho pipeline chạy. [click] Câu hỏi: sàn nào đang bán, và pipeline có chậm lại không. [click] Insight: Shopee là đường vàng, đỉnh cao nhất, đúng với tỷ trọng sàn trong dữ liệu. Các đường độ trễ phẳng: chặng Event Hubs tới Stream Analytics khoảng 130 mili giây, và tổng từ lúc gửi hơn 500 mili giây.",
        "Khi độ trễ vượt 5,000 mili giây trong một phút, Grafana gửi alert tới Telegram. Đó là alert duy nhất của Grafana; các cảnh báo gian lận do Function gửi, để không trùng tin."]),
    31: ("Top 10 tỉnh", [
        "Panel cuối trong ảnh là top 10 tỉnh theo GMV.",
        "[click] Nó là GMV của 10 tỉnh cao nhất. [click] Người xem là kinh doanh và người trực sale. [click] Câu hỏi: vùng nào đang bán tốt nhất. [click] Insight: tỉnh đứng đầu có GMV gấp khoảng hai lần tỉnh thứ hai. Điều này hợp lý, vì dữ liệu giả lập phân 34 tỉnh theo dân số.",
        "Trong báo cáo Power BI có bản đồ cùng ý nghĩa, nhưng dành cho phân tích sau."]),
    32: ("Telegram", [
        "Cuối cùng là nơi đội vận hành thực sự nhận cảnh báo: Telegram, trên điện thoại.",
        "[click] Đây là tin thật trong nhóm khi chạy demo. Mỗi tin có số cảnh báo, giờ, tên luật, đối tượng và ngưỡng. Ví dụ tin lúc 04:29 gộp ba cảnh báo bot, cho ba người dùng, mỗi người 12 đơn trong một phút, ngưỡng là 10.",
        "[click] Kỹ thuật thứ nhất: Stream Analytics có thể gửi cả một lô, Function gộp lô đó thành một tin. [click] Thứ hai là chặn lặp 10 phút. [click] Lý do là Telegram chỉ nhận 20 tin mỗi phút mỗi nhóm, gửi từng cái sẽ bị chặn. [click] Cuối cùng, nhóm gọi thẳng Bot API sendMessage qua HTTPS, không cần thư viện, token nằm trong app settings."]),
    # ------------------------------------------------------------------ Phần 6
    41: ("Terraform và OIDC", [
        "Phần cuối là cách nhóm vận hành. Toàn bộ tài nguyên trong resource group đều là code Terraform, thay đổi nào cũng đi theo một quy trình.",
        "[click] Làm trên nhánh. [click] Mở pull request. [click] CI bắt buộc chạy hai kiểm tra là lint-test và terraform validate, chưa xanh thì không merge được. [click] Merge vào main. [click] Cuối cùng một thành viên chạy tay workflow terraform: plan, apply, hoặc destroy Event Hubs.",
        "[click] Về đăng nhập, Actions không có client secret. Nó xin token từ Entra ID bằng federated credential gắn đúng repo. [click] State của Terraform nằm trên Blob, có versioning và khóa xóa. Riêng cơ sở dữ liệu SQL miễn phí phải dùng provider azapi, vì azurerm chưa hỗ trợ. [click] Và plan báo đỏ nếu có hủy hoặc thay thế tài nguyên, region bị giới hạn trong năm vùng cho phép."]),
    42: ("Quy trình buổi test", [
        "Event Hubs và Stream Analytics tính tiền theo giờ, nên mỗi buổi test nhóm làm đúng sáu bước.",
        "[click] Apply, rồi chạy fill_env để lấy khóa mới, vì khóa đổi mỗi lần dựng lại. Start Stream Analytics, chạy producer. [click] Xong thì stop Stream Analytics trước, rồi mới destroy Event Hubs.",
        "[click] Giá theo giờ: Event Hubs 0.03 USD mỗi đơn vị mỗi giờ, Stream Analytics khoảng 0.155 USD mỗi giờ khi chạy, Synapse serverless 6 USD mỗi terabyte quét, và cơ sở dữ liệu SQL miễn phí.",
        "[click] Bài học thật: ngày 15 và 16/11 nhóm apply qua CI rồi quên, Event Hubs sống 26.5 giờ, mất khoảng 0.80 USD, lúc đó chiếm hai phần ba hóa đơn tháng. Từ đó thành quy tắc: test xong là tắt."]),
    43: ("Chi phí thật", [
        "Đây là ảnh thật từ Azure portal, không phải số ước tính. Tổng chi phí cả đồ án là 2.14 USD trên ngân sách 30 USD.",
        "Ảnh bên trái chia theo dịch vụ: Event Hubs 1.07 và Stream Analytics 0.55 USD, tức hai dịch vụ tính theo giờ chạy chiếm phần lớn. Synapse khoảng 0.30 USD, Storage 0.21 USD. SQL và Functions gần như bằng không.",
        "Ảnh bên phải trên là budget: nhóm đặt cảnh báo ở 50, 80 và 100%, cộng một cảnh báo theo dự báo, gửi qua email. Ảnh dưới là gói SQL miễn phí, còn khoảng 82,953 vCore-giây trong tháng.",
        "Số này chưa có buổi quay demo sáng nay, vì Cost Management trễ 8 đến 24 giờ."]),
    44: ("Bảo mật", [
        "Nhóm áp dụng nguyên tắc quyền tối thiểu, và nói rõ chỗ nào làm được, chỗ nào chưa.",
        "[click] Không có mật khẩu SQL: SQL và Synapse chỉ cho đăng nhập bằng Entra ID, và Stream Analytics ghi vào SQL bằng managed identity. [click] Quyền tối thiểu: ở Event Hubs có policy chỉ gửi và policy chỉ nghe; Grafana dùng một app chỉ có quyền đọc; thành viên chỉ đọc Blob. [click] Secret chỉ nằm trong file env và app settings, không bao giờ nằm trong Git; Power BI giới hạn xem bằng RLS.",
        "Nói thẳng giới hạn: Event Hubs dùng SAS tách hai policy, và Stream Analytics ghi vào Storage bằng account key, chưa dùng managed identity. Ảnh bên phải là danh sách quyền trên resource group, đã che email."]),
    45: ("Demo", [
        "Trước khi chạy: màn hình gồm năm ô, Grafana, Telegram, Power BI, Stream Analytics và producer. Mời thầy để ý đồng hồ ở góc dưới và cửa sổ Telegram bên phải.",
        "Mở file video demo-final-3min-clock.mp4, dài 3 phút 1 giây, từ file riêng. Nếu video lỗi, dùng ảnh trên slide.",
        "Sau video: sự cố thanh toán có cảnh báo khoảng hai phút sau khi đơn dừng; bot, săn voucher, sai giá cũng được báo về Telegram."]),
    46: ("Làm việc nhóm", [
        "Nhóm làm 5 tuần, 70 issue, 63 đã đóng tại lúc chốt báo cáo, và 41 pull request.",
        "Bảng công việc bên trái là GitHub Project. Ruleset ở trên là thứ bắt buộc mọi thay đổi vào main phải qua pull request và CI xanh. Bốn người dùng chung một resource group, mỗi người một quyền.",
        "Issue trễ hạn giữ nguyên milestone cũ để thấy tiến độ thật, không dời cho đẹp."]),
    47: ("Kết luận", [
        "Quay lại câu hỏi ở đầu: sự cố 18:10 mà dữ liệu gốc phải đến sáng hôm sau mới biết, hệ thống của nhóm báo về điện thoại sau khoảng hai phút, với chi phí tổng 2.14 USD.",
        "[click] Đạt: sự cố thật được báo sau khoảng hai phút, ba luật đầu đúng 100% trên kịch bản có nhãn, tuy mẫu nhỏ. [click] Chưa đạt: luật phát hiện sự cố thanh toán chưa bắt được mức giảm vừa phải, và nhóm chưa đo trực tiếp độ trễ đầu cuối. [click] Hướng tiếp theo: chỉnh ngưỡng luật bốn và thay Power BI real-time trước năm 2027.",
        "[click] Xin cảm ơn thầy và các bạn, mời thầy và các bạn đặt câu hỏi."]),
}
