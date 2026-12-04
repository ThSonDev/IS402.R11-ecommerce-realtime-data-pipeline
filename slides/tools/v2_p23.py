"""Deck v2, part 2 (Minh: data, Kafka, Event Hubs: slides 13-17) and part 3 (Thắng: Stream Analytics, medallion: 18-25)."""
from deck2 import (
    ARROW,
    AZ,
    BLUE,
    CW,
    EV_B,
    EV_Y,
    FM,
    FS,
    HARROW,
    HL,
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
    TINT_R,
    VL,
    B,
    G,
    M,
    P,
    T,
    builder,
    card,
    chip,
    code_panel,
    cw,
    cx,
    new_slide,
    reveal,
)

CH = EV_B - EV_Y


# ============================================================ PART 2 · Minh
@builder(13)
def s13():
    new_slide(13, "REES46 tháng 11/2019: một đợt sale thật và hai sự cố thật")
    P(IMG("charts", "eda-purchases-month.png"), M, EV_Y, cw(8), 276.8, "Số purchase theo giờ tháng 11/2019: đỉnh sale 17/11 và hai khoảng 0 đơn", frame=False, name="chart")
    x, w = cx(8), cw(4)
    blocks = [("67.5 triệu", "event · 3.7 triệu user", BLUE, TINT), ("8 lần", "17/11 so với ngày thường", BLUE, TINT),
              ("0 đơn mua", "khoảng 38 giờ và 12 giờ", RED, TINT_R), ("2.86 → 1.19 GB", "CSV.gz → Parquet · JSON ~43 GB", NAVY, TINT)]
    for i, (num, lb, col, fl) in enumerate(blocks):
        y = EV_Y + i * 74
        card(x, y, w, 66, fill=fl)
        T(x + 16, y + 2, w - 32, 34, num, size=28, bold=True, color=col, valign="m")
        T(x + 16, y + 36, w - 32, 28, lb, size=16, valign="m")
    LG("kaggle", M, EV_B - 20, 20)
    T(M + 28, EV_B - 16, CW - 28, 16, "REES46, Kaggle mkechinov/ecommerce-behavior-data-from-multi-category-store. Dung lượng: docs/minh-report.md mục 1 (JSON ~637 byte/event, phát lại cả tháng).", size=12, color=SUB)



@builder(14)
def s14():
    new_slide(14, "Dữ liệu lai: hành vi thật, bối cảnh giả lập có seed, gian lận chèn có nhãn")
    cards = [("Thật", BLUE, "FFFFFF", "Hành vi mua: xem, thêm giỏ, mua (REES46)"),
             ("Giả lập", NAVY, "FFFFFF", "Sàn, 34 tỉnh theo dân số, thanh toán, thiết bị. Có seed"),
             ("Có nhãn", RED, "FFFFFF", "Gian lận chèn vào, gắn nhãn để chấm điểm")]
    names = []
    for i, (pill, col, tc, tx) in enumerate(cards):
        y = EV_Y + i * 108
        card(M, y, cw(5), 96)
        chip(pill, M + 12, y + 12, 108, 32, fill=col, color=tc, size=18)
        nm = T(M + 12, y + 50, cw(5) - 24, 44, tx, size=18, color=NAVY)
        names.append(nm)
    rows = [("event_type", '"purchase"', "thật"), ("user_id", "512386086", "thật"), ("product_id", "1004856", "thật"),
            ("price_vnd", "3319657", "thật, đổi sang VND"), ("device_id", '"dev_8a41c2d93f07"', "giả lập"), ("channel", '"shopee"', "giả lập"), ("province_code", '"HCM"', "giả lập"),
            ("payment_method", '"momo"', "giả lập"), ("is_fraud", "false", "nhãn"), ("scenario", "null", "nhãn")]
    lines = ["{{cm|{ // một event JSON}}"]
    for k, v, tag in rows:
        col = "kw" if tag == "giả lập" else ("lr" if tag == "nhãn" else "white")
        body = f'  "{k}": {v},'.ljust(34)
        lines.append("{{" + col + "|" + body + "}}{{cm|// " + tag + "}}")
    lines.append("}")
    code_panel(cx(5), EV_Y, cw(7), CH, lines, size=18, name="code")
    reveal(*names[0:1])
    reveal(*names[1:2])
    reveal(*names[2:3])


@builder(15)
def s15():
    new_slide(15, "Cùng một producer chạy trên Kafka local và Event Hubs, chỉ đổi cấu hình")
    pw = (CW - G) / 2
    code_panel(M, EV_Y, pw, 168, [
        "{{cm|# Dev: Kafka local (Docker)}}", "KAFKA_BOOTSTRAP_SERVERS=", "  localhost:9092", "KAFKA_SECURITY_PROTOCOL=", "  {{kw|PLAINTEXT}}"], size=18, name="cfg_local")
    code_panel(M + pw + G, EV_Y, pw, 168, [
        "{{cm|# Cloud: Event Hubs (Kafka endpoint)}}", "KAFKA_BOOTSTRAP_SERVERS=", "  <namespace>", "  .servicebus.windows.net:9093", "KAFKA_SECURITY_PROTOCOL=", "  {{kw|SASL_SSL}}"], size=16, name="cfg_cloud")
    chip("chỉ đổi .env, không sửa code", M + CW / 2 - 150, EV_Y + 168 + 4, 300, 28, fill=BLUE, size=16, name="chip")
    y = EV_Y + 168 + 48
    cols = [("python", "Một producer Python", "thư viện confluent-kafka 2.11"), ("apachekafka", "Dev: Kafka 3.9 trong Docker", "kèm Kafka UI để xem partition"),
            ("event_hubs", "Cloud: Event Hubs Standard", "có Kafka endpoint (Basic thì không), cổng 9093, TLS")]
    names = []
    for i, (ic, h1, h2) in enumerate(cols):
        x = cx(4 * i)
        if ic in ("apachekafka", "python"):
            LG(ic, x, y, 40, f"ic{i}")
        else:
            AZ(ic, x, y, 40, f"ic{i}")
        nm = T(x + 52, y - 2, cw(4) - 52, 90, [{"text": h1, "font": FS}, {"text": h2, "color": SUB, "size": 18}], name=f"col{i}")
        names.append((f"ic{i}", nm))
    for a, b in names:
        reveal(a, b)


@builder(16)
def s16():
    new_slide(16, "Event Hubs: 4 partition, key theo user, mỗi bên chỉ có đúng quyền cần")
    # producer
    LG("python", M, EV_Y + 96, 48, "ic_py")
    T(M - 8, EV_Y + 148, 64, 28, "Producer", size=16, color=SUB, align="c")
    # hub container
    hx, hw, hh = M + 96, 292, 232
    card(hx, EV_Y, hw, hh, fill=TINT, name="hub")
    AZ("event_hubs", hx + 12, EV_Y + 8, 36, "ic_eh")
    T(hx + 56, EV_Y + 8, hw - 68, 36, [{"text": "hub events", "font": FS}], valign="m")
    parts = []
    for i in range(4):
        parts.append(T(hx + 16, EV_Y + 56 + i * 42, hw - 32, 34, f"partition {i}", size=18, color="FFFFFF", font=FS, fill=BLUE, valign="m", lc=12,
                       geom="roundRect", adj="adj:val 20000", name=f"part{i}"))
    ARROW(M + 52, EV_Y + 120, hx - 2, EV_Y + 120)
    ax = hx + hw + 48
    ARROW(hx + hw + 2, EV_Y + 120, ax - 2, EV_Y + 120)
    AZ("stream_analytics", ax, EV_Y + 96, 48, "ic_asa")
    T(ax - 24, EV_Y + 148, 96, 56, ["Stream", "Analytics"], size=16, color=SUB, align="c")
    T(hx + hw - 4, EV_Y + 76, 56, 36, "group", size=16, font=FM, color=BLUE, align="c", name="cg")
    # policies
    T(hx, EV_Y + hh + 16, hw / 2 - 6, 56, [{"text": "policy gửi", "font": FS, "size": 16}, {"text": "chỉ gửi được", "color": SUB, "size": 16}], valign="m", fill=TINT_B, lc=8,
      geom="roundRect", adj="adj:val 15000", name="pol1")
    T(hx + hw / 2 + 6, EV_Y + hh + 16, hw / 2 - 6, 56, [{"text": "policy nghe", "font": FS, "size": 16}, {"text": "chỉ nghe được", "color": SUB, "size": 16}], valign="m", fill=TINT_B, lc=8,
      geom="roundRect", adj="adj:val 15000", name="pol2")
    # right facts
    x, w = cx(8) + 8, cw(4) - 8
    facts = [("Key = user_id", "cùng user luôn vào cùng partition, giữ thứ tự theo user"), ("4 partition", "đọc song song, cố định từ lúc dựng"),
             ("1 TU · giữ 1 ngày", "mức nhận kịp hoàn toàn ~1,000 event/giây")]
    fn = []
    for i, (a, b_) in enumerate(facts):
        fn.append(T(x, EV_Y + i * 104, w, 96, [{"text": a, "size": 22, "font": FS, "color": BLUE if i == 0 else NAVY}, {"text": b_, "color": SUB}], name=f"fact{i}"))
    reveal(*parts)
    reveal("pol1", "pol2")
    for f_ in fn:
        reveal(f_)


@builder(17)
def s17():
    new_slide(17, "Dừng ở ×4 vì 243 × 4 ≈ 970 vẫn dưới mức 1,000 event/giây mà 1 đơn vị Event Hubs nhận kịp")
    x0, wbar = M, CW
    vmax = 2500.0

    def xv(v):
        return x0 + v / vmax * wbar

    by = EV_Y + 104
    B(xv(0), by, xv(1000) - xv(0), 40, fill=BLUE, name="seg1")
    B(xv(1000), by, xv(1550) - xv(1000), 40, fill=TINT_B, name="seg2")
    B(xv(1550), by, xv(2266) - xv(1550), 40, fill=TINT, name="seg3")
    T(xv(0) + 12, by, 300, 40, "nhận kịp hoàn toàn", size=18, color="FFFFFF", font=FS, valign="m")
    T(xv(1000) + 8, by, xv(1550) - xv(1000) - 12, 40, "dừng ~1,500", size=18, color=NAVY, valign="m")
    T(xv(1550) + 8, by, xv(2266) - xv(1550) - 12, 40, "ngắn hạn", size=18, color=SUB, valign="m")
    # markers above the bar
    for v, lb, col in ((243, "243\nđỉnh dữ liệu gốc", NAVY), (970, "×4 ≈ 970", BLUE)):
        VL(xv(v), by - 28, 28, color=col, wt=2.5)
        if v == 243:
            T(xv(v) - 70, by - 84, 160, 56, ["243", {"text": "đỉnh dữ liệu gốc", "size": 16, "color": SUB}], size=22, font=FS, color=col, align="c", name="m243")
        else:
            T(xv(v) - 70, by - 84, 150, 56, ["×4 ≈ 970", {"text": "mức phát lại", "size": 16, "color": SUB}], size=22, font=FS, color=col, align="c", name="m970")
    # ticks below
    for v, lb in ((1000, "1,000"), (1500, "~1,500"), (2266, "2,266")):
        VL(xv(v), by + 40, 14, color=LINE_D, wt=2)
        T(xv(v) - 50, by + 56, 100, 28, lb, size=20, font=FS, align="c", color=NAVY)
    T(xv(0), by + 56, 140, 28, "event/giây", size=16, color=SUB)
    # facts
    ty = by + 112
    facts = [("Producer không nghẽn", "gửi ~37,500 ev/s, gấp 25 lần"),
             ("Giới hạn là dung lượng", "1 TU = 1 MB/giây ≈ 1,570 event 637 byte"),
             ("Bị từ chối = 0", "Event Hubs làm chậm thay vì từ chối")]
    for i, (a, b_) in enumerate(facts):
        T(cx(4 * i), ty, cw(4), 80, [{"text": a, "font": FS, "size": 20}, {"text": b_, "color": SUB, "size": 18}], name=f"f{i}")
    T(M, EV_B - 16, CW, 16, "Nguồn: docs/producer-throughput.md (đo 1 TU, 1 máy, 1 buổi đo).", size=12, color=SUB)
    reveal("seg1", "m243", "m970")
    reveal("seg2", "seg3")
    reveal("f0")
    reveal("f1")
    reveal("f2")


# ============================================================ PART 3 · Thắng
@builder(18)
def s18():
    new_slide(18, "Stream Analytics: viết bằng SQL, Azure lo hạ tầng, có sẵn cửa sổ thời gian và mô hình bất thường")
    AZ("stream_analytics", M, EV_Y, 96, "ic_asa")
    T(M, EV_Y + 108, 120, 28, "PaaS", size=20, font=FS, color=BLUE)
    T(M, EV_Y + 140, 130, 90, "V2, 1/3 SU", size=18, color=SUB)
    qx = M + 150
    qw = (CW - 150 - G) / 2
    qh = (CH - 24 - G) / 2
    quads = [("Vì sao chọn", "Thầy yêu cầu. Viết bằng SQL, query là file trong Git. Có sẵn event time, cửa sổ, JOIN, hàm ML."),
             ("Làm gì", "Một job: KPI mỗi phút theo sàn × tỉnh, 4 luật, đo độ trễ, ghi 7 đầu ra."),
             ("Khả năng", "Chạy ổn ở ~300 event/giây: buổi chạy 22/11 gần 500,000 event, lỗi đầu ra 0."),
             ("Giới hạn", "Tính tiền khi đang chạy (~0.155 USD/giờ). 5 receiver mỗi partition. Chờ event trễ nên KPI chậm 1–3 phút.")]
    names = []
    for i, (h1, tx) in enumerate(quads):
        x = qx + (i % 2) * (qw + G)
        y = EV_Y + (i // 2) * (qh + G)
        nm = f"q{i}"
        card(x, y, qw, qh, fill=TINT_R if i == 3 else TINT, name=nm)
        T(x + 12, y + 8, qw - 24, 28, h1, size=20, font=FS, color=RED if i == 3 else BLUE, name=f"qh{i}")
        T(x + 12, y + 40, qw - 24, qh - 48, tx, size=18, color=NAVY, name=f"qt{i}")
        names.append((nm, f"qh{i}", f"qt{i}"))
    for tup in names:
        reveal(*tup)
    T(M, EV_B - 16, CW, 16, "Nguồn: CLAUDE.md (giá japaneast 20/10/2026), docs/e2e-run.md.", size=12, color=SUB)


@builder(19)
def s19():
    new_slide(19, "Một query đọc Event Hubs một lần rồi chia ra 7 đầu ra")
    lines = [
        "{{kw|WITH}} ev {{kw|AS}} (",
        "  {{kw|SELECT}} *, GetMetadataPropertyValue(...)",
        "  {{kw|FROM}} [events] {{kw|TIMESTAMP BY}} event_time",
        "),",
        "kpi {{kw|AS}} (",
        "  {{kw|SELECT}} System.Timestamp() {{kw|AS}} window_end,",
        "    channel, province_code,",
        "    {{kw|COUNT(DISTINCT}} order_id) {{kw|AS}} order_count",
        "  {{kw|FROM}} ev",
        "  {{kw|GROUP BY}} channel, province_code,",
        "    {{kw|TUMBLINGWINDOW}}(minute, 1)",
        "),",
        "bot {{kw|AS}} ( ... {{kw|FROM}} ev ... ),",
        "{{cm|-- multi_account, price_glitch, ...}}",
    ]
    code_panel(M, EV_Y, cw(7), CH - 24, lines, size=16, name="code")
    x, w = cx(7) + 8, cw(5) - 8
    outs = [("Power BI · 1", "KPI mỗi phút", "powerbi", "lg"), ("Data Lake · 2", "event thô · KPI", "storage", "az"),
            ("Azure SQL · 3", "KPI · độ trễ · cảnh báo", "sql_database", "az"), ("Function · 1", "cảnh báo → Telegram", "functions", "az")]
    names = []
    for i, (nm, mono, ic, kind) in enumerate(outs):
        y = EV_Y + i * 80
        if kind == "lg":
            LG(ic, x, y + 10, 40, f"oi{i}")
        else:
            AZ(ic, x, y + 10, 40, f"oi{i}")
        T(x + 52, y, w - 52, 76, [{"text": nm, "font": FS, "size": 20}, {"text": "" + mono, "size": 16, "color": SUB}], name=f"ot{i}")
        names.append((f"oi{i}", f"ot{i}"))
    for a, b_ in names:
        reveal(a, b_)
    T(M, EV_B - 16, CW, 16, "Trích và rút gọn từ stream/query.asaql. Mỗi FROM [events] là một receiver, tối đa 5 mỗi partition và consumer group, nên chỉ đọc một lần.", size=12, color=SUB)


@builder(20)
def s20():
    new_slide(20, "Bốn luật dùng bốn kỹ thuật của Stream Analytics")
    cols = [150, 290, 240, CW - 150 - 290 - 240 - 3 * 18]
    rows = [["**Bot gom hàng**", "{{mono|TUMBLINGWINDOW}} 1 phút + {{mono|COUNT DISTINCT}}", "> 10 đơn / user / phút", ["100% / 100%", "3/3 user"]],
            ["**Săn voucher**", "{{mono|HOPPINGWINDOW}} 10 phút, bước 1 phút", "> 3 tài khoản mới / thiết bị / voucher", ["100% / 100%", "2/2 thiết bị"]],
            ["**Sai giá**", "{{mono|JOIN}} bảng tham chiếu {{mono|price_list}}", "giá thấp hơn tham chiếu > 50%", ["100% / 100%", "3/3 sản phẩm"]],
            ["**Sự cố thanh toán**", "{{mono|AnomalyDetection_SpikeAndDip}} + {{mono|LAG}}", "đơn/phút giảm bất thường", ["{{red|bắt khi về 0,}}", "{{red|chưa bắt −40%}}"]]]
    # cells with line breaks: build with the shared table helper by splitting paragraphs manually
    xs = [M]
    for c in cols[:-1]:
        xs.append(xs[-1] + c + 18)
    for i, h in enumerate(["Luật", "Kỹ thuật", "Điều kiện", "P / R"]):
        T(xs[i], EV_Y, cols[i], 32, h, color=SUB, font=FS, valign="m")
    HL(M, EV_Y + 32, CW, color=LINE_D)
    rh = 66
    y = EV_Y + 32
    for ri, row in enumerate(rows):
        for ci, cell in enumerate(row):
            paras = cell if isinstance(cell, list) else [cell]
            size = 18 if ci in (1, 3) else 20
            T(xs[ci], y, cols[ci], rh, paras, size=size, valign="m", name=f"r{ri}c{ci}")
        y += rh
        if ri < 3:
            HL(M, y, CW, color=LINE)
    for ri in range(4):
        reveal(*[f"r{ri}c{ci}" for ci in range(4)])
    T(M, EV_B - 16, CW, 16, "Mẫu nhỏ, đo trên kịch bản chèn có nhãn, buổi chạy 22/11. Bot: cửa sổ tumbling có thể chia đơn qua ranh giới phút. Nguồn: stream/query.asaql, docs/e2e-run.md, docs/thang-report.md.", size=12, color=SUB)


@builder(21)
def s21():
    new_slide(21, "Tính theo giờ xảy ra, không theo giờ đến: nếu không, số sai mà không có lỗi nào báo")
    lw = cw(6)
    bw = (lw - G) / 2
    ky = EV_Y + 64
    xN, xN1 = M, M + bw + G
    for i, nm in enumerate(["Phút N", "Phút N+1"]):
        T(M + i * (bw + G), ky, bw, 48, nm, font=FS, align="c", valign="m", fill=TINT_B, geom="roundRect", adj="adj:val 12000", name=f"bk{i}")
    dx = xN + bw - 24
    B(dx - 8, EV_Y + 4, 16, 16, fill=NAVY, r=8, name="evdot")
    T(M, EV_Y - 2, bw - 44, 28, "event xảy ra", size=18, color=SUB, align="r", valign="m", name="evl")
    B(dx - 6, EV_Y + 24, 12, ky - EV_Y - 28, fill=BLUE, geom="downArrow", name="ar_ok")
    HL(dx + 8, EV_Y + 12, xN1 + bw / 2 - dx - 8, color=RED, wt=3)
    B(xN1 + bw / 2 - 6, EV_Y + 12, 12, ky - EV_Y - 16, fill=RED, geom="downArrow", name="ar_bad")
    T(xN, ky + 56, bw, 56, ["{{blue|theo giờ xảy ra}}", {"text": "vào phút N: đúng", "size": 18, "color": SUB}], align="c", name="lb_ok")
    T(xN1, ky + 56, bw, 56, ["{{red|theo giờ đến}}", {"text": "vào N+1: lệch", "size": 18, "color": SUB}], align="c", name="lb_bad")
    T(M, ky + 120, lw, 72, [{"text": "Bẫy: Adjust", "font": FS, "color": RED}, {"text": "event trễ quá mức chờ (60 giây) bị đổi timestamp, rơi sang phút khác", "size": 18}],
      fill=TINT_R, valign="m", geom="roundRect", adj="adj:val 10000", lc=12, name="trap")
    x, w = cx(6) + 8, cw(6) - 8
    w2 = (w - G) / 2
    for i, (num, lb) in enumerate([("16/16", "phút khớp dữ liệu gốc"), ("0", "event bị dời phút")]):
        T(x + i * (w2 + G), EV_Y, w2, 72, num, size=54, bold=True, color=BLUE, valign="m", name=f"n{i}")
        T(x + i * (w2 + G), EV_Y + 80, w2, 54, lb, name=f"nl{i}")
    T(x, EV_Y + 140, w, 52, "5% event gửi trễ cố ý, mỗi event trễ 50 giây: dưới mức chờ 60 giây", color=SUB, size=18, name="n5")
    T(x, EV_Y + 204, w, 72, ["Đánh đổi: số liệu hiện sau **1–3 phút**", {"text": "chờ event trễ thì số mới chốt", "color": SUB, "size": 18}], valign="m", fill=TINT, geom="roundRect", adj="adj:val 10000", lc=16, name="trade")
    T(M, EV_B - 16, CW, 16, "Nguồn: docs/event-time-policy.md; e2e 17/11 (76,790 event, 3,803 trễ, late-delay 50 s).", size=12, color=SUB)
    reveal("bk0", "bk1")
    reveal("evdot", "evl", "ar_ok", "lb_ok")
    reveal("ar_bad", "lb_bad")
    reveal("trap")
    reveal("n0", "nl0", "n1", "nl1", "n5")
    reveal("trade")



@builder(22)
def s22():
    new_slide(22, "Chạy thật lộ ba lỗi của luật; sửa theo định" + NB + "nghĩa, không chỉnh ngưỡng cho khớp")
    cols = [372, 236, CW - 372 - 236 - 36]
    xs = [M, M + 372 + 18, M + 372 + 236 + 36]
    for j, h in enumerate(["Vấn đề phát hiện", "Sửa", "Kết quả"]):
        T(xs[j], EV_Y, cols[j], 32, h, color=SUB, font=FS, valign="m")
    HL(M, EV_Y + 32, CW, color=LINE_D)
    rows = [(["**Săn voucher**", "Cửa sổ cố định cắt 6 tài khoản thành 3+3"], "Cửa sổ trượt 10 phút, bước 1 phút", "Recall 50% → 100%"),
            (["**Sai giá**", "Báo nhầm sản phẩm giá cao"], "Chỉ báo khi giá thấp", "Precision 60% → 100%"),
            (["**Sự cố thanh toán**", "Báo nhầm lúc đơn tăng lại"], "Chỉ bắt chiều giảm", "Precision 40% → 100%")]
    y = EV_Y + 32
    for i, (p_, f, r_) in enumerate(rows):
        T(xs[0], y, cols[0], 80, p_, valign="m", name=f"a{i}")
        T(xs[1], y, cols[1], 80, f, valign="m", name=f"b{i}")
        T(xs[2], y, cols[2], 80, r_, valign="m", color=BLUE, font=FS, name=f"c{i}")
        y += 80
        if i < 2:
            HL(M, y, CW, color=LINE)
    for i in range(3):
        reveal(f"a{i}", f"b{i}", f"c{i}")


@builder(23)
def s23():
    new_slide(23, "Kiến trúc bronze, silver, gold: file thô, view sạch, star schema cho báo cáo")
    AZ("stream_analytics", M, EV_Y + 70, 56, "ic_asa")
    T(M - 8, EV_Y + 130, 72, 44, ["Stream", "Analytics"], size=14, color=SUB, align="c")
    sw = (CW - 72 - 2 * 40) / 3
    stages = [("Bronze", "storage", "Data Lake (ADLS Gen2)", ["Parquet nguyên trạng", "ASA ghi file mỗi ≤ 1 phút (~57 file/giờ)", "chia theo giờ, kèm KPI JSON"]),
              ("Silver", "synapse", "Synapse serverless view", ["ép kiểu, lấy cột partition từ đường dẫn", "bỏ dòng hỏng", "dedup theo event_id"]),
              ("Gold", "synapse", "Star schema", ["fact_events + 5 bảng chiều", "view, không copy dữ liệu", "Power BI đọc lớp này"])]
    prev_right = M + 60
    shapes = []
    for i, (nm, ic, sub, bullets) in enumerate(stages):
        x = M + 72 + i * (sw + 40)
        cname = f"st{i}"
        card(x, EV_Y, sw, 232, fill=TINT, name=cname)
        T(x + 12, EV_Y + 8, sw - 24, 32, nm, size=24, font=FS, color=BLUE, name=f"sh{i}")
        AZ(ic, x + sw - 52, EV_Y + 8, 40, f"si{i}")
        T(x + 12, EV_Y + 44, sw - 24, 28, sub, size=16, color=SUB, name=f"ss{i}")
        T(x + 12, EV_Y + 80, sw - 24, 148, bullets, size=18, before=6, name=f"sb{i}")
        shapes.append((cname, f"sh{i}", f"si{i}", f"ss{i}", f"sb{i}"))
        HARROW(prev_right, EV_Y + 116, x - 2, name=f"ar{i}")
        prev_right = x + sw + 2
    code_panel(M, EV_Y + 248, CW, 56, ["{{kw|lake}}/raw_archive/{{cm|2026}}/{{cm|11}}/{{cm|22}}/{{cm|09}}/*.parquet   {{cm|← yyyy/MM/dd/HH, đọc bằng filepath()}}"], size=16, name="tree")
    for i, tup in enumerate(shapes):
        reveal(f"ar{i}", *tup)
    reveal("tree", "tree_t")


@builder(24)
def s24():
    new_slide(24, "Gold là star schema: một bảng sự kiện ở giữa, năm bảng chiều xung quanh")
    dw, gap = 124, 22
    cym = EV_Y + CH / 2 - 8
    fx = M + dw + 2 * gap
    fw, fh = 156, 72
    T(fx, cym - fh / 2, fw, fh, [{"text": "fact_events", "font": FM, "size": 18}, {"text": "mỗi dòng một event", "size": 14, "color": "FFFFFF"}],
      align="c", valign="m", fill=BLUE, color="FFFFFF", geom="roundRect", adj="adj:val 12000", name="fact")
    tl, tr = M + dw + gap, fx + fw + gap
    VL(tl, cym - 90, 180, color=LINE_D, wt=2)
    VL(tr, cym - 90, 180, color=LINE_D, wt=2)
    HL(tl, cym, fx - tl, color=LINE_D, wt=2)
    HL(fx + fw, cym, tr - fx - fw, color=LINE_D, wt=2)
    dims = [("dim_date", "theo giờ", M, cym - 90), ("dim_channel", "3 sàn", M, cym + 90),
            ("dim_product", "sản phẩm", tr + gap, cym - 90), ("dim_province", "34 tỉnh", tr + gap, cym + 90)]
    names = ["fact"]
    for i, (nm, sub, dx, dy) in enumerate(dims):
        HL(dx + dw if dx == M else tr, dy, gap, color=LINE_D, wt=2)
        T(dx, dy - 28, dw, 56, [{"text": nm, "font": FM, "size": 14}, {"text": sub, "size": 14, "color": SUB}], align="c", valign="m", fill=TINT,
          geom="roundRect", adj="adj:val 12000", name=f"d{i}")
        names.append(f"d{i}")
    VL(fx + fw / 2, cym + fh / 2, 54, color=LINE_D, wt=2)
    T(fx + fw / 2 - dw / 2 - 4, cym + fh / 2 + 54, dw + 8, 56, [{"text": "dim_payment", "font": FM, "size": 14}, {"text": "thanh toán", "size": 14, "color": SUB}],
      align="c", valign="m", fill=TINT, geom="roundRect", adj="adj:val 12000", name="d4")
    names.append("d4")
    x, w = cx(7) + 8, cw(5) - 8
    techs = [("filepath()", "lấy cột partition từ đường dẫn file, để lọc theo giờ"), ("Lọc partition trước, dedup sau", "ROW_NUMBER chặn prune nên lọc trên events_raw trước"),
             ("Chỉ là view", "tính tiền theo TB quét, ~6 USD/TB")]
    tn = []
    for i, (a_, b_) in enumerate(techs):
        tn.append(T(x, EV_Y + i * 104, w, 100, [{"text": a_, "font": FM if i == 0 else FS, "size": 20, "color": BLUE if i == 0 else NAVY}, {"text": b_, "color": SUB, "size": 18}], name=f"tc{i}"))
    reveal(*names)
    for t_ in tn:
        reveal(t_)
    T(M, EV_B - 16, CW, 16, "Nguồn: warehouse/README.md, docs/architecture.md (Star schema), CLAUDE.md (giá Synapse serverless 6 USD/TB quét).", size=12, color=SUB)


@builder(25)
def s25():
    new_slide(25, "Ở 1.2 GB laptop nhanh hơn Synapse serverless; cloud thắng ở chỗ khác")
    _, py, _, ph = P(IMG("charts", "benchmark-laptop-synapse.png"), M, EV_Y, cw(7), 232, "Thời gian tổng hợp cả tháng: laptop 0.56 và 2.37 giây, Synapse serverless 86.6 giây", frame=False, name="bench")
    T(M, py + ph + 12, cw(7), 52, "Cùng phép tổng hợp cả tháng: 89 dòng, 67,501,979 event. Cloud thắng ở chỗ khác: chạy liên tục, nhiều người đọc cùng lúc.", color=SUB, size=18, name="cap")
    x, w = cx(7) + 8, cw(5) - 8
    stats = [("7.11 → 0.56 s", "Laptop 1: 1 luồng so với 32 luồng (4 luồng 1.66 s)", BLUE), ("86.6 s", "Synapse serverless; lần đầu (warm-up) 102.3 s", NAVY),
             ("0.011 USD", "một lần tổng hợp cả tháng trên serverless", NAVY)]
    for i, (a, b_, col) in enumerate(stats):
        T(x, EV_Y + i * 104, w, 100, [{"text": a, "size": 34, "bold": True, "color": col}, {"text": b_, "color": SUB, "size": 18}], name=f"s{i}")
    reveal("cap", "s0")
    reveal("s1")
    reveal("s2")
    T(M, EV_B - 16, CW, 16, "Nguồn: docs/minh-report.md mục 1.3 (median 3 lần, DuckDB; Laptop 1 Ryzen 9, Synapse japaneast).", size=12, color=SUB)
