"""Deck v2, part 4 (Sơn: Grafana and Telegram, slides 26-32)."""
from deck2 import (
    BLUE,
    CW,
    EV_B,
    EV_Y,
    FS,
    HL,
    IMG,
    LG,
    LINE_D,
    NAVY,
    SUB,
    B,
    M,
    T,
    builder,
    cw,
    cx,
    masks,
    new_slide,
    reveal,
    zoom_pic,
)

CH = EV_B - EV_Y
VP = (cx(0), EV_Y, cw(8), CH - 24)
GRAF = IMG("crop", "grafana.png")


@builder(26)
def s26():
    new_slide(26, "Hai dashboard cho hai nhóm người: Grafana cho vận hành, Power BI cho kinh doanh")
    lw = 150
    cwid = (CW - lw - 36) / 2
    xs = [M + lw + 18, M + lw + 18 + cwid + 18]
    LG("grafana", xs[0], EV_Y, 32, "lg_g")
    T(xs[0] + 40, EV_Y, cwid - 40, 32, "Grafana", size=22, font=FS, valign="m", name="hg")
    LG("powerbi", xs[1], EV_Y, 32, "lg_p")
    T(xs[1] + 40, EV_Y, cwid - 40, 32, "Power BI", size=22, font=FS, valign="m", name="hp")
    HL(M, EV_Y + 40, CW, color=LINE_D)
    rows = [("Ai xem", "Đội vận hành trực sale", "Kinh doanh, quản lý sàn, miền"),
            ("Nguồn", "Azure SQL (KPI, cảnh báo)", "Synapse gold + dataset streaming"),
            ("Độ tươi", "Theo phút, tự làm mới trang", "Real-time theo phút; lịch sử theo lô"),
            ("Cảnh báo", "1 alert: độ trễ > 5,000 ms", "Không (Telegram do Function)"),
            ("Quyền", "Một tài khoản, máy cá nhân", "RLS 6 vai trò qua Power BI App")]
    rh = 50
    for i, (lb, a, b_) in enumerate(rows):
        y = EV_Y + 44 + i * rh
        T(M, y, lw, rh, lb, font=FS, color=BLUE, valign="m", name=f"cl{i}")
        T(xs[0], y, cwid, rh, a, valign="m", name=f"ca{i}")
        T(xs[1], y, cwid, rh, b_, valign="m", name=f"cb{i}")
        if i < 4:
            HL(M, y + rh, CW, color=LINE_D if False else "DDE0E1", wt=1.5)
        reveal(f"cl{i}", f"ca{i}", f"cb{i}")
    T(M, EV_B - 16, CW, 16, "Cả hai đều theo phút vì Stream Analytics gom cửa sổ 1 phút; Grafana làm mới trang mỗi 5 giây. Nguồn: dashboards/grafana/README.md, METRICS.md.", size=12, color=SUB)


@builder(27)
def s27():
    new_slide(27, "Grafana war room: một màn hình cho người trực sale", transition="fade-400")
    zoom_pic(GRAF, (0, 0, 1500, 612), VP, "!!gf", "Dashboard Grafana war room trong buổi quay demo 24/11")
    masks(*VP)
    B(*VP, line=LINE_D, lw=1.5)
    items = [("Máy Sơn", "Grafana OSS chạy dạng Windows service, đọc Azure SQL"), ("Nạp từ Git", "data source, dashboard, alert đều là file (provisioning)"),
             ("1 alert", "độ trễ pipeline > 5,000 ms trong 1 phút")]
    names = []
    for i, (a, b_) in enumerate(items):
        names.append(T(cx(8), EV_Y + i * 96, cw(4), 92, [{"text": a, "font": FS, "size": 22, "color": BLUE if i == 0 else NAVY}, {"text": b_, "color": SUB, "size": 18}], name=f"gi{i}"))
    for n_ in names:
        reveal(n_)
    T(M, EV_B - 16, CW, 16, "Ảnh cắt từ video quay 24/11/2026 (1500×654): sẽ thay bằng ảnh chụp lại nếu có. Nguồn: dashboards/grafana/README.md.", size=12, color=SUB)


def _panel(n, title, rg, items):
    new_slide(n, title, transition="morph-700")
    zoom_pic(GRAF, rg, VP, "!!gf", "Dashboard Grafana war room (vùng phóng to)")
    masks(*VP)
    B(*VP, line=LINE_D, lw=1.5)
    names = [f"pt{i}" for i in range(4)]
    for i, (lb, tx) in enumerate(items):
        T(cx(8), EV_Y + i * 78, cw(4), 76, [{"text": lb, "font": FS, "color": BLUE, "size": 16}, {"text": tx, "size": 20}], name=names[i])
    for n_ in names:
        reveal(n_)
    T(M, EV_B - 16, CW, 16, "Ảnh cắt từ video quay 24/11/2026. Nguồn: dashboards/grafana/dashboards/war-room.json.", size=12, color=SUB)


@builder(28)
def s28():
    _panel(28, "Đơn hàng mỗi phút vọt lên rồi về 0: dấu hiệu sự cố thanh toán", (10, 50, 745, 423),
           [("LÀ GÌ", "Tổng GMV, số đơn, và đơn mỗi phút"), ("AI XEM", "Đội trực sale"), ("CÂU HỎI", "Sale đang chạy thế nào, còn đơn không?"),
            ("INSIGHT", "~100 đơn/phút, vọt ~400, rồi về 0 lúc ~04:22")])


@builder(29)
def s29():
    _panel(29, "Phễu mỗi phút: lượt xem vẫn chạy khi đơn về 0 là dấu hiệu sự cố thanh toán", (10, 230, 745, 603),
           [("LÀ GÌ", "Số view, cart, purchase mỗi phút"), ("AI XEM", "Đội trực sale"), ("CÂU HỎI", "Khách còn đi hết phễu không?"),
            ("INSIGHT", "View vẫn hơn 10 nghìn/phút khi đơn về 0")])


@builder(30)
def s30():
    _panel(30, "Độ trễ pipeline vượt 5,000 ms trong 1 phút là alert duy nhất của Grafana", (750, 130, 1485, 503),
           [("LÀ GÌ", "GMV theo sàn; độ trễ từng chặng"), ("AI XEM", "Đội vận hành, người giữ pipeline"), ("CÂU HỎI", "Sàn nào đang bán? Pipeline có chậm lại?"),
            ("INSIGHT", "Độ trễ phẳng; Event Hubs → ASA ~130 ms")])


@builder(31)
def s31():
    _panel(31, "Top 10 tỉnh theo GMV cho biết tiền đang đến từ đâu", (10, 300, 745, 612),
           [("LÀ GÌ", "GMV của 10 tỉnh cao nhất"), ("AI XEM", "Kinh doanh, người trực sale"), ("CÂU HỎI", "Vùng nào đang bán tốt nhất?"),
            ("INSIGHT", "Tỉnh đầu bảng gấp ~2 lần tỉnh thứ hai")])


@builder(32)
def s32():
    new_slide(32, "Telegram nhận một tin gộp nhiều cảnh báo, có tên luật, đối tượng và ngưỡng", transition="fade-400")
    vp = (cx(0), EV_Y, cw(5), CH - 24)
    zoom_pic(IMG("crop", "telegram.png"), (0, 70, 414, 380), vp, "!!tg", "Tin nhắn cảnh báo thật trong nhóm Telegram của buổi demo")
    masks(*vp)
    B(*vp, line=LINE_D, lw=1.5)
    x, w = cx(5) + 24, cw(7) - 24
    LG("telegram", x, EV_Y, 40, "tg_logo")
    T(x + 52, EV_Y, w - 52, 40, "Function: một lô thành một tin", size=22, font=FS, valign="m", name="tg_h")
    items = [("Gộp một lô", "Stream Analytics gửi lô cảnh báo; Function in thành một tin"), ("Chặn lặp 10 phút", "cùng cảnh báo không gửi lại"),
             ("Vì sao gộp", "Telegram chỉ nhận 20 tin mỗi phút mỗi nhóm"), ("Cách gọi", "Bot API sendMessage qua HTTPS, token ở app settings")]
    names = []
    for i, (a, b_) in enumerate(items):
        names.append(T(x, EV_Y + 56 + i * 56, w, 54, [{"text": a, "font": FS, "size": 20, "color": BLUE}, {"text": b_, "size": 18, "color": NAVY}], name=f"tp{i}"))
    reveal("tg_logo", "tg_h")
    for n_ in names:
        reveal(n_)
    T(M, EV_B - 16, CW, 16, "Ảnh cắt từ video quay 24/11/2026. Nguồn: functions/README.md, docs/architecture.md mục Luồng cảnh báo.", size=12, color=SUB)
