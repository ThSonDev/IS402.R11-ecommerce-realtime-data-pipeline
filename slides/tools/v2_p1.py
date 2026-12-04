"""Deck v2, part 1 (Sơn: opening, architecture tour, technology map: slides 1-12)."""
from deck2 import (
    AZ,
    BLUE,
    CW,
    EV_B,
    EV_Y,
    FS,
    HARROW,
    HL,
    IC,
    IMG,
    LG,
    LINE,
    LINE_D,
    NAVY,
    NB,
    RED,
    SUB,
    TINT,
    TINT_B,
    VL,
    B,
    G,
    M,
    P,
    T,
    builder,
    card,
    chip,
    cw,
    cx,
    masks,
    new_slide,
    reveal,
    zoom_pic,
)

CH = EV_B - EV_Y
K = 3.228                       # preview-px (2000 wide) -> arch.png px
ARCH = IMG("arch", "architecture.png")


def region(x0, y0, x1, y1):
    return tuple(int(v * K) for v in (x0, y0, x1, y1))


def fl(name, color="navy"):
    return IMG("web", f"{name}-{color}.png")


# ============================================================ 1 cover
@builder(1)
def s01():
    new_slide(1, None)
    uw = 56 * 2535 / 2048
    P(IMG("logo", "uit.png"), M, M, uw, 56, "Logo Trường Đại học Công nghệ Thông tin", frame=False)
    P(IMG("logo", "khoa-httt.png"), M + uw + 16, M, 56, 56, "Logo Khoa Hệ thống thông tin", frame=False)
    x0 = M + uw + 16 + 56 + 24
    T(x0, M, 420, 56, ["IS402.R11 · Điện toán đám mây", {"text": "GVHD: ThS. Hà Lê Hoài Trung", "color": SUB}], font=FS, valign="m")
    y = M + 56 + 24
    T(M, y, CW, 72, [{"text": "Đề tài gốc", "font": FS}, {"text": "Bài tập 04: Phân tích dữ liệu luồng và trực quan kết quả lên Power BI. Dữ liệu đơn hàng trong các hệ thống thương mại điện tử lớn như Tiki, Shopee, Lazada, …"}], size=18, color=SUB)
    y += 72 + 16
    lw = cw(8)
    T(M, y, lw, 24, "Đề tài của nhóm", size=20, color=BLUE, font=FS)
    T(M, y + 32, lw, 120, "Trung tâm giám sát Mega Sale real" + chr(0x2011) + "time cho thương hiệu điện tử bán đa" + NB + "sàn", size=32, font=FS, line=1.0)
    ty = y + 32 + 120 + 12
    rows = [["Phạm Nguyễn Thanh Sơn", "23521360"], ["Vũ Ngọc Bảo Thắng", "23521435"], ["Phạm Nguyễn Anh Tuấn", "23521726"], ["Trần Tuấn Minh", "23520959"]]
    for i, (nm, ms) in enumerate(rows):
        yy = ty + i * 30
        T(M, yy, 300, 30, nm, valign="m")
        T(M + 316, yy, 140, 30, ms, font="Consolas", color=SUB, valign="m")
        if i < 3:
            HL(M, yy + 30, 456, color=LINE)
    hx0 = cx(8) - 8
    hw = M + CW - hx0
    hy = y
    hh = ty + 120 - hy
    card(hx0, hy, hw, hh, fill=TINT, r=12)
    cy = hy + hh / 2
    s = 40
    hx = hx0 + 16
    LG("python", hx, cy - s / 2, s, "h_py")
    HARROW(hx + s + 2, cy, hx + s + 18, name="h_a1", h=12)
    AZ("event_hubs", hx + s + 20, cy - s / 2, s, "h_eh")
    HARROW(hx + 2 * s + 22, cy, hx + 2 * s + 38, name="h_a2", h=12)
    AZ("stream_analytics", hx + 2 * s + 40, cy - s / 2, s, "h_asa")
    tx = hx + 3 * s + 52
    top = cy - 96
    VL(tx, top + 20, 3 * 64, color=SUB, wt=2.5)
    ox = tx + 14
    outs = [("sql_database", "az"), ("storage", "az"), ("functions", "az"), ("powerbi", "lg")]
    names = ["h_py", "h_a1", "h_eh", "h_a2", "h_asa"]
    for i, (ic, kind) in enumerate(outs):
        yy = top + i * 64
        HL(tx, yy + 20, 14, color=SUB, wt=2.5)
        (AZ if kind == "az" else LG)(ic, ox, yy, s, f"h_o{i}")
        names.append(f"h_o{i}")
    reveal(*names[0:5])
    reveal(*names[5:])



# ============================================================ 2 incident
@builder(2)
def s02():
    new_slide(2, "Lúc 18:10 UTC ngày 14/11/2019, đơn mua về 0 dù khách vẫn xem" + NB + "hàng")
    P(IMG("charts", "eda-incident-14-11.png"), M, EV_Y, CW, EV_B - EV_Y - 24, "Lượt xem mỗi phút vẫn vài nghìn, đơn mua mỗi phút về 0 từ 18:10 UTC ngày 14/11/2019", frame=False)
    LG("kaggle", M, EV_B - 20, 20)
    T(M + 28, EV_B - 16, CW - 28, 16, "Dữ liệu thật REES46, tháng 11/2019 · đếm theo phút, giờ UTC", size=12, color=SUB)


# ============================================================ 3 four risks
@builder(3)
def s03():
    new_slide(3, "Mega Sale gấp nhiều lần ngày thường: sai một phút là mất" + NB + "tiền")
    T(M, EV_Y, CW, 32, "Giả định: một thương hiệu đồ điện tử bán cùng lúc trên **Shopee, Lazada, Tiki**", valign="m")
    risks = [("bot", "Bot gom hàng", "Một tài khoản đặt hàng loạt", "khách thật hết hàng để mua", NAVY),
             ("ticket_diagonal", "Săn voucher", "Một thiết bị tạo nhiều tài khoản mới", "mất tiền khuyến mãi", NAVY),
             ("tag_error", "Sai giá", "Sản phẩm bị đăng giá thấp bất thường", "bán lỗ từng đơn", NAVY),
             ("payment", "Sự cố thanh toán", "Đơn đột ngột về 0", "mất doanh thu từng phút", RED)]
    cwid = (CW - G) / 2
    chh = 116
    for i, (ic, nm, ds, hq, col) in enumerate(risks):
        x = M + (i % 2) * (cwid + G)
        y = EV_Y + 44 + (i // 2) * (chh + G)
        card(x, y, cwid, chh, name=f"rc{i}")
        IC(fl(ic, "red" if col == RED else "navy"), x + 16, y + 14, 40, f"ri{i}", nm)
        T(x + 72, y + 10, cwid - 88, 32, nm, size=24, font=FS, color=col, name=f"rn{i}")
        T(x + 72, y + 44, cwid - 88, 28, ds, color=SUB, size=18, name=f"rd{i}")
        T(x + 72, y + 78, cwid - 88, 30, "→ " + hq, size=20, font=FS, color=col, name=f"rh{i}")
    for i in range(4):
        reveal(f"rc{i}", f"ri{i}", f"rn{i}", f"rd{i}", f"rh{i}")


# ============================================================ 4 who needs what
@builder(4)
def s04():
    new_slide(4, "Ba nhóm người dùng đặt ra ba yêu cầu: real-time, cảnh báo tự động, phân quyền")
    rows = [("alert", "Đội vận hành", "trực sale", "Cảnh báo trong vài phút, gửi thẳng tới điện thoại", "cảnh báo tự động"),
            ("data_bar_vertical", "Bộ phận kinh doanh", "", "Doanh thu, số đơn theo sàn và theo tỉnh, cập nhật liên tục", "real-time"),
            ("lock_closed", "Quản lý từng sàn, từng miền", "", "Chỉ xem số liệu của mình", "phân quyền")]
    rh = 88
    for i, (ic, who, sub, need, tag) in enumerate(rows):
        y = EV_Y + i * (rh + G)
        card(M, y, CW, rh, name=f"w{i}")
        IC(fl(ic, "blue"), M + 24, y + (rh - 40) / 2, 40, f"wi{i}", who)
        T(M + 88, y, 224, rh, [who] + ([{"text": sub, "color": SUB, "font": "Segoe UI"}] if sub else []), size=22, font=FS, valign="m", name=f"wn{i}")
        T(M + 328, y, 330, rh, need, valign="m", name=f"wd{i}")
        chip(tag, M + CW - 24 - 190, y + (rh - 40) / 2, 190, 40, name=f"wt{i}")
        reveal(f"w{i}", f"wi{i}", f"wn{i}", f"wd{i}", f"wt{i}")


# ============================================================ 5 goals
@builder(5)
def s05():
    new_slide(5, "Làm đúng 4 luật, đo bằng precision, recall, độ trễ và chi" + NB + "phí")
    hw = (CW - G) / 2
    card(M, EV_Y, hw, 80)
    T(M + 16, EV_Y + 8, hw - 32, 64, [{"text": "Làm", "color": BLUE, "font": FS}, "KPI theo phút + **đúng 4 luật** cảnh báo"], valign="m")
    card(M + hw + G, EV_Y, hw, 80)
    T(M + hw + G + 16, EV_Y + 8, hw - 32, 64, [{"text": "Không làm", "color": SUB, "font": FS}, "Boom hàng COD, các luật ngoài 4 luật"], valign="m")
    y = EV_Y + 80 + 24
    T(M, y, CW, 24, "Thước đo thành công", color=SUB, font=FS)
    y += 32
    mw = cw(4)
    ms = [("checkmark_circle", "Precision / recall", "Bắt đúng, bắt đủ: đo trên dữ liệu có nhãn"), ("timer", "Độ trễ", "Từ lúc có event đến lúc có cảnh báo"),
          ("money", "Chi phí", "Chi phí cloud thật, lấy từ Cost Management")]
    for i, (ic, nm, ds) in enumerate(ms):
        x = cx(4 * i)
        card(x, y, mw, 136, fill=TINT_B, name=f"m{i}")
        IC(fl(ic, "blue"), x + 16, y + 16, 32, f"mi{i}", nm)
        T(x + 64, y + 16, mw - 80, 32, nm, size=24, font=FS, valign="m", name=f"mn{i}")
        T(x + 16, y + 60, mw - 32, 60, ds, name=f"md{i}")
        reveal(f"m{i}", f"mi{i}", f"mn{i}", f"md{i}")
    T(M, EV_Y + 80 + 24 + 32 + 136 + 12, CW, 32, "Loại bài toán: thu thập, xử lý luồng, lưu trữ, trực quan · Loại dữ liệu: dataset REES46 phát lại thành luồng event", size=18, color=SUB, name="kind")
    reveal("kind")


# ============================================================ 6-10 architecture tour
VPT = (M, EV_Y, CW, 262)


def tour(n, title, rg, caption, transition="morph-700"):
    new_slide(n, title, transition=transition)
    zoom_pic(ARCH, region(*rg), VPT, "!!arch", "Kiến trúc hệ thống giám sát Mega Sale real-time (vẽ bằng draw.io)")
    masks(*VPT)
    B(*VPT, line=LINE_D, lw=1.5)
    if caption:
        T(M, EV_Y + 272, CW, 32, caption, size=20, valign="m", name="cap")
    T(M, EV_B - 16, CW, 16, "Nguồn: docs/architecture.drawio.svg (số ①–⑬ là luồng dữ liệu, chữ A–E là điều khiển), docs/architecture.md.", size=12, color=SUB)


@builder(6)
def s06():
    tour(6, "Một hệ thống, ba luồng dữ liệu và một lớp điều khiển", (60, 90, 1950, 1040),
         "", transition="fade-400")
    legend = [("0078D4", "real-time"), ("C43E00", "vận hành, cảnh báo"), ("107C10", "lịch sử"), ("7030A0", "điều khiển")]
    lx = M
    for col, lb in legend:
        B(lx, EV_Y + 272 + 15, 36, 3, fill=col)
        T(lx + 44, EV_Y + 272, 190, 32, lb, size=20, valign="m")
        lx += 44 + 20 + len(lb) * 10 + 16


@builder(7)
def s07():
    tour(7, "Luồng real-time: event tới Stream Analytics trong dưới nửa giây, KPI lên Power BI sau 1–3 phút", (70, 446, 1250, 800),
         "①–④ tới Stream Analytics dưới nửa giây · ⑤ KPI sang Power BI sau 1–3 phút")


@builder(8)
def s08():
    tour(8, "Từ Stream Analytics, kết quả rẽ ra Power BI, Azure SQL với Grafana, và Function với Telegram", (860, 225, 1950, 552),
         "Cảnh báo đi hai đường: Function → Telegram, và Azure SQL → Grafana")


@builder(9)
def s09():
    tour(9, "Luồng lịch sử: mọi event được lưu để phân tích lại và dựng báo cáo", (840, 640, 1950, 973),
         "Data Lake → Synapse serverless → Power BI (báo cáo lịch sử, RLS)")


@builder(10)
def s10():
    tour(10, "Điều khiển: mọi thứ là code; CI/CD đăng nhập Azure bằng OIDC, không cần secret", (540, 98, 1340, 338),
         "A–C: Git → Actions → Terraform · D: Entra ID · E: Actions xin token OIDC")


# ============================================================ 11 event path
@builder(11)
def s11():
    new_slide(11, "Event đến Stream Analytics trong dưới nửa giây; KPI hiện sau 1–3 phút vì cố ý chờ event trễ")
    nw, nh = 130, 96
    ny = EV_Y + 8
    mid = ny + nh / 2
    g12, g3 = 100, CW - 4 * nw - 200
    xs = [M, M + nw + g12, M + 2 * (nw + g12)]
    xs.append(xs[2] + nw + g3)
    labels = [("python", "lg", "Producer"), ("event_hubs", "az", "Event Hubs"), ("stream_analytics", "az", "Stream Analytics"), ("powerbi", "lg", "KPI hiện lên")]
    for i, (ic, kind, lb) in enumerate(labels):
        T(xs[i], ny, nw, nh, lb, font=FS, align="c", valign="b", fill=BLUE if i == 2 else TINT, color="FFFFFF" if i == 2 else NAVY,
          geom="roundRect", adj="adj:val 10000", lc=6, name=f"n{i}", size=18)
        (AZ if kind == "az" else LG)(ic, xs[i] + nw / 2 - 18, ny + 8, 36, f"ni{i}")
    for i, (txt, col) in enumerate([("≈120 ms", NAVY), ("≈130 ms", NAVY), ("1–3 phút", BLUE)]):
        gx = xs[i] + nw
        gw = [g12, g12, g3][i]
        HARROW(gx + 8, mid, gx + gw - 8, color=BLUE if i == 2 else SUB, name=f"ga{i}")
        T(gx, ny - 4, gw, 28, txt, size=22 if i == 2 else 20, font=FS, color=col, align="c", valign="m", name=f"gt{i}")
    T(xs[2] + nw + 12, mid + 16, g3 - 24, 84, "chờ cửa sổ 1" + NB + "phút + event trễ 60" + NB + "s", color=SUB, align="c", name="wait")
    by = ny + nh + 24
    HL(xs[0], by, xs[2] - xs[0] - 8, color=SUB, wt=2)
    T(xs[0], by + 8, xs[2] - xs[0] - 8, 28, "≈250 ms: cộng hai chặng đầu", color=SUB, align="c", valign="m", name="sum")
    ty = ny + nh + 72
    tcx = xs[2] + nw / 2
    B(tcx - 8, ny + nh, 16, ty - ny - nh, fill=SUB, geom="downArrow", name="da")
    T(tcx - 18 - 170, ty - 46, 170, 44, ["Phát hiện", "1–2 phút"], color=NAVY, font=FS, align="r", valign="m", name="det")
    T(xs[2], ty, nw, 84, "Telegram", font=FS, align="c", valign="b", fill=TINT, geom="roundRect", adj="adj:val 10000", name="tg", size=18)
    LG("telegram", xs[2] + nw / 2 - 18, ty + 6, 36, "tgi")
    T(M, EV_B - 32, CW, 32, "Hai chặng đầu đo riêng ngày 22/11 (ack 120 ms, Event Hubs → ASA 130 ms), nên con số chỉ là ước tính; đo trực tiếp gửi → ASA ngày 17/11 được khoảng 476 ms. Phát hiện → Telegram: theo video demo 24/11 (04:20:48 → 04:23).", size=12, color=SUB)
    reveal("n0", "ni0", "ga0", "gt0", "n1", "ni1")
    reveal("ga1", "gt1", "n2", "ni2", "sum")
    reveal("ga2", "gt2", "n3", "ni3", "wait")
    reveal("da", "det", "tg", "tgi")



# ============================================================ 12 technology map
@builder(12)
def s12():
    new_slide(12, "Mỗi chặng một công nghệ, mỗi dịch vụ một nhóm IaaS/PaaS/FaaS/SaaS, và mỗi lựa chọn đều có lý do")
    cols = [96, 312, 100, CW - 96 - 312 - 100 - 54]
    xs = [M]
    for c in cols[:-1]:
        xs.append(xs[-1] + c + 18)
    for i, h in enumerate(["Chặng", "Dịch vụ", "Nhóm", "Vì sao chọn"]):
        T(xs[i], EV_Y, cols[i], 28, h, color=SUB, font=FS, valign="m", size=18)
    HL(M, EV_Y + 28, CW, color=LINE_D)
    rows = [("Nhận", [("event_hubs", "az", "Event Hubs"), ("apachekafka", "lg", "Kafka API")], "PaaS", "Nói giao thức Kafka, tách quyền"),
            ("Xử lý", [("stream_analytics", "az", "Stream Analytics")], "PaaS", "SQL, event time, hàm ML có sẵn"),
            ("Lưu", [("storage", "az", "Data Lake"), ("synapse", "az", "Synapse")], "PaaS", "Parquet rẻ, serverless tính theo TB quét"),
            ("Hiển thị", [("powerbi", "lg", "Power BI"), ("grafana", "lg", "Grafana")], "tự vận hành", "Power BI cho kinh doanh, Grafana cho vận hành"),
            ("Cảnh báo", [("functions", "az", "Functions"), ("telegram", "lg", "Telegram")], "FaaS · SaaS", "Gộp tin, tính tiền theo lần chạy"),
            ("Hạ tầng", [("terraform", "lg", "Terraform"), ("githubactions", "lg", "Actions")], "công cụ · SaaS", "Mọi thứ là code, triển khai bằng OIDC")]
    rh = 44
    for ri, (stage, svcs, grp, why) in enumerate(rows):
        y = EV_Y + 28 + ri * rh
        T(xs[0], y, cols[0], rh, stage, font=FS, valign="m", color=BLUE, name=f"st{ri}")
        nm = [f"st{ri}"]
        x = xs[1]
        for (ic, kind, label) in svcs:
            sn = f"sv{ri}_{label}"
            (AZ if kind == "az" else LG)(ic, x, y + 8, 30, sn)
            T(x + 36, y, 146 if len(svcs) == 1 else 108, rh, label, size=18, valign="m", name=f"sl{ri}_{label}")
            nm += [sn, f"sl{ri}_{label}"]
            x += 148
        T(xs[2], y, cols[2] + 20, rh, grp, size=16, font=FS, valign="m", color=NAVY, name=f"gp{ri}")
        T(xs[3], y, cols[3], rh, why, size=18, valign="m", name=f"wy{ri}")
        nm += [f"gp{ri}", f"wy{ri}"]
        if ri < len(rows) - 1:
            HL(M, y + rh, CW, color=LINE)
        reveal(*nm)
    T(M, EV_B - 16, CW, 16, "Không có IaaS (không máy ảo). Azure SQL PaaS, Entra ID SaaS; Grafana chạy máy cá nhân, ngoài cloud. Nguồn: docs/son-report.md mục 1.", size=12, color=SUB)
