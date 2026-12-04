"""Deck v2, slides added for the rubric: read/write speed (17.3), region latency (17.6), Parquet theory (24.6),
quotas (43.5), mobile layout (40.5), references (47.5). Ids with a fraction slot between two existing slides."""
from deck2 import (
    BLUE,
    CW,
    DOC,
    EV_B,
    EV_Y,
    FS,
    HL,
    LINE,
    LINE_D,
    NAVY,
    RED,
    SUB,
    B,
    M,
    P,
    T,
    builder,
    cw,
    cx,
    mix,
    new_slide,
    reveal,
)

CH = EV_B - EV_Y
LIGHT = mix(BLUE, 0.45)


def hbars(x, y, label_w, bar_max, rows, vmax, bh=30, pitch=44, fmt="{:.1f}"):
    """horizontal bars; rows = [(label, value, color, name)]. returns names."""
    names = []
    for i, (lb, v, col, nm) in enumerate(rows):
        yy = y + i * pitch
        T(x, yy, label_w, bh, lb, size=18, valign="m", align="r", name=nm + "_l")
        B(x + label_w + 8, yy + 2, max(4, bar_max * v / vmax), bh - 4, fill=col, name=nm + "_b")
        T(x + label_w + 8 + bar_max * v / vmax + 8, yy, 110, bh, fmt.format(v), size=18, font=FS, valign="m", name=nm + "_v")
        names += [nm + "_l", nm + "_b", nm + "_v"]
    return names


# ============================================================ 17.3 read / write speed (Minh)
@builder(17.3)
def s173():
    new_slide(17.3, "Ghi vào Event Hubs 1 đơn vị nhận kịp 1,000 event/giây; đọc từ Kafka local ~700,000, đọc Event Hubs chưa đo")
    cols = [150, 330, CW - 150 - 330 - 36]
    xs = [M, M + 150 + 18, M + 150 + 330 + 36]
    for i, h in enumerate(["Hướng", "Đường đi", "Tốc độ đo được"]):
        T(xs[i], EV_Y, cols[i], 28, h, color=SUB, font=FS, valign="m", size=18)
    HL(M, EV_Y + 28, CW, color=LINE_D)
    rows = [("Ghi", "Producer → Kafka local", "~37,500 event/giây"),
            ("Ghi", "Producer → Event Hubs, nhận kịp hoàn toàn", "1,000 event/giây"),
            ("Ghi", "Producer → Event Hubs, ổn định / ngắn hạn", "~1,500 / 2,266 event/giây"),
            ("Đọc", "Một consumer ← Kafka local", "~700,000 event/giây (~430 MB/giây)"),
            ("Đọc", "Một consumer ← Event Hubs", "{{sub|chưa đo}}"),
            ("Giới hạn", "1 đơn vị Event Hubs theo tài liệu", "vào 1 MB/giây hoặc 1,000 ev/s; ra 2 MB/giây hoặc 4,096 ev/s")]
    rh = 44
    for ri, (a, b_, c) in enumerate(rows):
        y = EV_Y + 28 + ri * rh
        T(xs[0], y, cols[0], rh, a, font=FS, valign="m", color=BLUE if a == "Ghi" else (RED if a == "Giới hạn" else NAVY), name=f"a{ri}")
        T(xs[1], y, cols[1], rh, b_, size=18, valign="m", name=f"b{ri}")
        T(xs[2], y, cols[2], rh, c, size=18, valign="m", font=FS, name=f"c{ri}")
        if ri < len(rows) - 1:
            HL(M, y + rh, CW, color=LINE)
        reveal(f"a{ri}", f"b{ri}", f"c{ri}")
    T(M, EV_B - 16, CW, 16, "Đo ghi: 1 đơn vị, 1 máy, 1 buổi. Đo đọc ngày 20/11/2026: 2,000,000 event mỗi lần, 2 loạt × 3 lần; còn trong bộ nhớ đệm: 1.0–2.1 triệu ev/s.", size=12, color=SUB)


# ============================================================ 17.6 latency by region (Minh)
@builder(17.6)
def s176():
    new_slide(17.6, "Ba region chênh nhau vài chục mili giây; koreacentral thấp nhất cả hai lần, nhưng hai lần đo chưa đủ kết luận chắc")
    lw = cw(7)
    T(M, EV_Y - 4, lw, 28, "Độ trễ trung bình gửi → xác nhận của Event Hubs (ms)", size=18, color=SUB, valign="m")
    data = [("japaneast", 117.9, 121.6), ("koreacentral", 106.8, 98.0), ("centralindia", 126.4, 114.5)]
    lab = 150
    barmax = lw - lab - 8 - 90
    y0 = EV_Y + 36
    names = []
    for i, (rg, a, b_) in enumerate(data):
        y = y0 + i * 78
        T(M, y, lab, 66, rg, size=18, font=FS, valign="m", align="r", name=f"rg{i}")
        for j, (v, col, tag) in enumerate(((a, BLUE, "lần 1"), (b_, LIGHT, "lần 2"))):
            yy = y + j * 34
            B(M + lab + 8, yy + 2, barmax * v / 140, 28, fill=col, name=f"br{i}{j}")
            T(M + lab + 8 + barmax * v / 140 + 8, yy, 90, 32, f"{v}", size=18, font=FS, valign="m", name=f"bv{i}{j}")
        names.append((f"rg{i}", f"br{i}0", f"bv{i}0", f"br{i}1", f"bv{i}1"))
    T(M + 8, y0 + 3 * 78 - 8, lw - 8, 24, "{{sub|Hai cột mỗi region: lần 1 (đậm), lần 2 (nhạt)}}", size=16, name="pct")
    x, w = cx(7) + 8, cw(5) - 8
    items = [("Chỉ đo ack", "producer → Event Hubs; qua Stream Analytics chỉ có ở japaneast"), ("Cách đo", "2,000 event 600 byte, 50 ev/s, 1 đơn vị, 4 partition; hai cột mỗi region là lần đo 1 và 2"),
             ("Giới hạn", "máy đo ở Việt Nam; 0 lỗi cả 6 lần; namespace tạm đã xóa ngay")]
    ts = []
    for i, (a, b_) in enumerate(items):
        ts.append(T(x, EV_Y + i * 100, w, 96, [{"text": a, "font": FS, "size": 20, "color": RED if i == 2 else BLUE}, {"text": b_, "size": 18}], name=f"it{i}"))
    for tup in names:
        reveal(*tup)
    reveal("pct")
    for t_ in ts:
        reveal(t_)
    T(M, EV_B - 16, CW, 16, "Đo ngày 22/11/2026, Event Hubs Standard 1 đơn vị, đo từ lúc gọi gửi đến lúc nhận xác nhận (delivery callback).", size=12, color=SUB)


# ============================================================ 24.6 Parquet theory (Thắng)
@builder(24.6)
def s246():
    new_slide(24.6, "Parquet nhanh hơn vì lưu theo cột: chỉ đọc 330 MB trên file 1.19 GB, nhanh hơn CSV.gz khoảng 5 lần")
    lw = cw(7)
    T(M, EV_Y - 4, lw, 28, "Thời gian cùng một truy vấn trên cả tháng (giây, DuckDB)", size=18, color=SUB, valign="m")
    rows = [("CSV.gz", 60.49, NAVY, "f0"), ("JSON.gz", 58.57, NAVY, "f1"), ("Parquet, chuyển lại", 31.63, LIGHT, "f2"), ("Parquet, file gốc", 11.83, BLUE, "f3")]
    names = hbars(M, EV_Y + 32, 190, lw - 190 - 8 - 90, rows, 60.49, pitch=48, fmt="{:.2f}")
    T(M, EV_Y + 32 + 4 * 48 + 4, lw, 52, ["{{sub|Dung lượng: CSV.gz 2.86 GB · JSON.gz 3.30 GB · Parquet 1.19 GB}}", "{{sub|Hai thanh Parquet cùng định dạng, khác cách ghi file; chưa đo nguyên nhân.}}"], size=16, name="sizes")
    x, w = cx(7) + 8, cw(5) - 8
    pts = [("Lưu theo cột", "chỉ đọc cột cần: Synapse quét 330 MB dù file 1.19 GB (4 cột)"), ("Nén theo cột", "cùng kiểu dữ liệu nằm cạnh nhau nên nén tốt (Zstandard)"),
           ("Thống kê min/max", "mỗi nhóm dòng có min/max để bỏ qua phần không khớp"), ("Gộp file nhỏ (CETAS)", "57 → 16 file, 29.44 → 10.54 MiB: −71.9% file, −64.2% dung lượng")]
    ts = []
    for i, (a, b_) in enumerate(pts):
        ts.append(T(x, EV_Y + i * 78, w, 76, [{"text": a, "font": FS, "size": 18, "color": BLUE}, {"text": b_, "size": 18}], name=f"th{i}"))
    reveal(*names[0:3], "f1_l", "f1_b", "f1_v")
    reveal(*names[6:12])
    reveal("sizes")
    for t_ in ts[:3]:
        reveal(t_)
    reveal(ts[3])
    T(M, EV_B - 16, CW, 16, "Đo cả tháng 67,501,979 dòng, median 3 lần, laptop i3-1220P 4 luồng. CETAS thử trên 1 giờ dữ liệu, chưa đưa vào luồng chạy.", size=12, color=SUB)


# ============================================================ 40.5 mobile (Tuấn)
@builder(40.5)
def s405():
    new_slide(40.5, "Báo cáo có bố cục riêng cho điện thoại: đã thử trên máy thật, có nút chuyển trang")
    files = [("tuan-mobile-trang1-a.jpg", "Trang 1: thẻ KPI"), ("tuan-mobile-trang1-b.jpg", "Trang 1: bộ lọc và nút điều hướng"), ("tuan-mobile-trang3.jpg", "Trang 3: bản đồ"), ("tuan-mobile-trang4.jpg", "Trang 4: cảnh báo")]
    h = CH - 64
    wph = h * 870 / 1883
    names = []
    for i, (f, cap) in enumerate(files):
        x = M + i * (wph + 12)
        P(DOC("img", f), x, EV_Y, wph, h, "Báo cáo Power BI trên điện thoại: " + cap, name=f"ph{i}")
        T(x - 4, EV_Y + h + 4, wph + 8, 44, cap, size=16, color=SUB, align="c", name=f"pc{i}")
        names.append((f"ph{i}", f"pc{i}"))
    tx = M + 4 * (wph + 12) + 12
    tw = M + CW - tx
    items = [("Thử trên điện thoại thật", "ảnh chụp từ ứng dụng Power BI"), ("Nút chuyển trang", "hàng nút 1–4 ở ảnh thứ hai"), ("Cùng bộ lọc", "thời gian, danh mục, sàn")]
    ts = []
    for i, (a, b_) in enumerate(items):
        ts.append(T(tx, EV_Y + i * 100, tw, 96, [{"text": a, "font": FS, "size": 20, "color": BLUE}, {"text": b_, "size": 18}], name=f"mi{i}"))
    reveal(names[0][1], names[1][1])
    reveal(names[2][1], names[3][1])
    for t_ in ts:
        reveal(t_)
    T(M, EV_B - 16, CW, 16, "Ảnh chụp trên điện thoại thật; bố cục dành cho điện thoại có ở cả 4 trang.", size=12, color=SUB)


# ============================================================ 43.5 quotas (Sơn)
@builder(43.5)
def s435():
    new_slide(43.5, "Bảy giới hạn quyết định cách nhóm vận hành: mỗi giới hạn có một cách giải")
    cols = [250, 340, CW - 250 - 340 - 36]
    xs = [M, M + 250 + 18, M + 250 + 340 + 36]
    for i, h in enumerate(["Giới hạn", "Giá trị", "Cách xử lý"]):
        T(xs[i], EV_Y, cols[i], 28, h, color=SUB, font=FS, valign="m", size=18)
    HL(M, EV_Y + 28, CW, color=LINE_D)
    rows = [("Event Hubs, 1 đơn vị", "vào 1,000 ev/s; ra 4,096 ev/s", "phát lại tối đa ×4"),
            ("Stream Analytics", "5 người đọc mỗi partition và consumer group", "đọc một lần, chia nhánh"),
            ("Azure SQL gói miễn phí", "100,000 vCore-giây và 32 GB mỗi tháng", "dừng Grafana sau buổi"),
            ("Telegram", "20 tin mỗi phút mỗi nhóm", "Function gộp tin"),
            ("Region Azure for Students", "5 vùng được phép", "chặn sẵn trong cấu hình"),
            ("Power BI Pro dùng thử", "đến khoảng 18/12/2026", "demo trước ngày này"),
            ("Ngân sách", "30 USD mỗi tháng", "cảnh báo 50 / 80 / 100%")]
    rh = 38
    for ri, row in enumerate(rows):
        y = EV_Y + 28 + ri * rh
        nm = []
        for ci, cell in enumerate(row):
            n_ = f"q{ri}{ci}"
            T(xs[ci], y, cols[ci], rh, cell, size=16 if ci else 18, valign="m", font=FS if ci == 0 else "Segoe UI", name=n_)
            nm.append(n_)
        if ri < len(rows) - 1:
            HL(M, y + rh, CW, color=LINE)
        reveal(*nm)
    T(M, EV_B - 16, CW, 16, "Giá trị theo tài liệu Microsoft Learn (Event Hubs, Stream Analytics, Azure SQL) và Telegram Bots FAQ; quan sát khi triển khai.", size=12, color=SUB)


# ============================================================ 47.5 references (Sơn)
@builder(47.5)
def s475():
    new_slide(47.5, "Tài liệu tham khảo")
    refs = [("REES46, eCommerce behavior data, Kaggle, 2019.", "kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store"),
            ("Microsoft Learn, Azure Event Hubs scalability.", "learn.microsoft.com/azure/event-hubs/event-hubs-scalability"),
            ("Microsoft Learn, Event Hubs quotas and limits.", "learn.microsoft.com/azure/event-hubs/event-hubs-quotas"),
            ("Microsoft Learn, Stream Analytics window functions.", "learn.microsoft.com/azure/stream-analytics/stream-analytics-window-functions"),
            ("Microsoft Learn, Anomaly detection (Stream Analytics).", "learn.microsoft.com/azure/stream-analytics/stream-analytics-machine-learning-anomaly-detection"),
            ("Microsoft Learn, Time handling and event ordering.", "learn.microsoft.com/azure/stream-analytics/event-ordering"),
            ("Microsoft Learn, Troubleshoot Stream Analytics inputs.", "learn.microsoft.com/azure/stream-analytics/stream-analytics-troubleshoot-input"),
            ("Microsoft Learn, Serverless SQL pool practices.", "learn.microsoft.com/azure/synapse-analytics/sql/best-practices-serverless-sql-pool"),
            ("Microsoft Learn, Azure SQL Database free offer.", "learn.microsoft.com/azure/azure-sql/database/free-offer"),
            ("Telegram, Bots FAQ.", "core.telegram.org/bots/faq"),
            ("Microsoft Learn, Row-level security with Power BI.", "learn.microsoft.com/power-bi/enterprise/service-admin-rls"),
            ("Microsoft Learn, Power BI real-time streaming.", "learn.microsoft.com/power-bi/connect-data/service-real-time-streaming"),
            ("Apache Parquet documentation.", "parquet.apache.org/docs"),
            ("Terraform Registry, azurerm provider.", "registry.terraform.io/providers/hashicorp/azurerm")]
    half = 7
    colw = (CW - 24) / 2
    for i, (a, u) in enumerate(refs):
        x = M + (i // half) * (colw + 24)
        y = EV_Y - 8 + (i % half) * 46
        T(x, y, colw, 44, [{"text": f"[{i + 1}] {a}", "size": 14}, {"text": u, "size": 12, "color": BLUE}], name=f"rf{i}")
