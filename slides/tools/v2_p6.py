"""Deck v2, part 6 (Sơn: Terraform/OIDC, cost, security, demo, teamwork, closing: slides 41-47)."""
from deck2 import (
    AZ,
    BLUE,
    CW,
    EV_B,
    EV_Y,
    FS,
    HARROW,
    IMG,
    LG,
    LINE_D,
    NAVY,
    NB,
    RED,
    SUB,
    TINT,
    TINT_R,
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


@builder(41)
def s41():
    new_slide(41, "Hạ tầng là code, triển khai bằng OIDC: không có secret trong CI")
    steps = ["Nhánh", "Pull request", "CI bắt buộc", "Merge vào main", "Terraform"]
    sub = ["", "", "lint, test, validate", "", "plan · apply · destroy"]
    n = len(steps)
    sw = (CW - (n - 1) * 24) / n
    names = []
    for i, st in enumerate(steps):
        x = M + i * (sw + 24)
        T(x, EV_Y, sw, 72, [{"text": st, "font": FS, "size": 18, "color": "FFFFFF" if i in (2, 4) else NAVY}] + ([{"text": sub[i], "size": 14, "color": "FFFFFF" if i in (2, 4) else SUB}] if sub[i] else []),
          align="c", valign="m", fill=BLUE if i in (2, 4) else TINT, geom="roundRect", adj="adj:val 10000", lc=6, name=f"fl{i}")
        names.append(f"fl{i}")
        if i < n - 1:
            HARROW(x + sw + 2, EV_Y + 36, x + sw + 22, name=f"fa{i}", h=14)
            names.append(f"fa{i}")
    reveal("fl0")
    for i in range(1, n):
        reveal(f"fa{i - 1}", f"fl{i}")
    cy = EV_Y + 96
    cwid = (CW - 2 * G) / 3
    cards = [("OIDC, không secret", "Actions xin token từ Entra ID bằng federated credential gắn đúng repo; không có client secret trong GitHub.", "githubactions"),
             ("State an toàn", "State Terraform ở Blob, có versioning và khóa xóa. azapi cho SQL free offer vì azurerm chưa hỗ trợ.", "storage"),
             ("Chặn sai sót", "plan báo đỏ nếu có destroy hoặc replace. Region chỉ trong 5 vùng được phép.", "terraform")]
    for i, (h1, tx, ic) in enumerate(cards):
        x = M + i * (cwid + G)
        card(x, cy, cwid, 200, name=f"kc{i}")
        (AZ if ic == "storage" else LG)(ic, x + 12, cy + 12, 36, f"ki{i}")
        T(x + 56, cy + 12, cwid - 68, 36, h1, size=20, font=FS, valign="m", name=f"kh{i}")
        T(x + 12, cy + 56, cwid - 24, 140, tx, size=18, color=NAVY, name=f"kt{i}")
        reveal(f"kc{i}", f"ki{i}", f"kh{i}", f"kt{i}")
    T(M, EV_B - 16, CW, 16, "Nguồn: docs/architecture.md mục IaC và CI/CD, .github/workflows/, CLAUDE.md mục Azure.", size=12, color=SUB)


@builder(42)
def s42():
    new_slide(42, "Event Hubs và Stream Analytics tính tiền theo giờ, nên mỗi buổi test là bật rồi tắt")
    steps = ["apply", "lấy khóa", "start ASA", "producer", "stop ASA", "xóa Event Hubs"]
    n = len(steps)
    sw = (CW - (n - 1) * 12) / n
    for i, st in enumerate(steps):
        x = M + i * (sw + 12)
        last = i >= 4
        T(x, EV_Y, sw, 56, [{"text": str(i + 1), "size": 14, "color": "FFFFFF" if last else SUB}, {"text": st, "size": 16, "color": "FFFFFF" if last else NAVY}],
          align="c", valign="m", fill=BLUE if last else TINT, geom="roundRect", adj="adj:val 12000", lc=4, name=f"sp{i}")
    cwid = (CW - 3 * G) / 4
    prices = [("0.03 USD", "mỗi TU mỗi giờ (Event Hubs)"), ("~0.155 USD", "mỗi giờ khi ASA chạy (1/3 SU)"), ("6 USD", "mỗi TB Synapse quét"), ("0 USD", "SQL free offer, 100,000 vCore-giây")]
    for i, (a, b_) in enumerate(prices):
        x = M + i * (cwid + G)
        T(x, EV_Y + 76, cwid, 96, [{"text": a, "size": 26, "bold": True, "color": BLUE}, {"text": b_, "size": 16, "color": SUB}], name=f"pr{i}")
    card(M, EV_Y + 188, CW, 104, fill=TINT_R, name="lesson")
    T(M + 16, EV_Y + 196, CW - 32, 88, [{"text": "Bài học 15–16/11", "font": FS, "color": RED}, "Apply qua CI rồi quên: Event Hubs sống 26.5 giờ, khoảng 0.80 USD, từng chiếm 2/3 hóa đơn tháng."], valign="m", name="lesson_t")
    reveal(*[f"sp{i}" for i in range(4)])
    reveal(*[f"sp{i}" for i in (4, 5)])
    reveal(*[f"pr{i}" for i in range(4)])
    reveal("lesson", "lesson_t")
    T(M, EV_B - 16, CW, 16, "Giá japaneast (Azure Retail Prices API, 20/10/2026). Nguồn: CLAUDE.md mục Chi phí, docs/son-report.md mục 2.", size=12, color=SUB)


@builder(43)
def s43():
    new_slide(43, "Cả đồ án tốn 2.14 USD trên budget 30 USD, theo số liệu từ Azure portal", transition="fade-400")
    lw = cw(6)
    _, py, _, ph = P(IMG("crop", "cost-donut.png"), M, EV_Y, lw, CH - 56, "Cost Management theo dịch vụ: Event Hubs 1.07, Stream Analytics 0.55, Synapse 0.30, Storage 0.21 USD", name="cost")
    T(M, py + ph + 8, lw, 28, "Chi phí theo dịch vụ (Cost Management)", color=SUB, size=18, name="cap1")
    rx = cx(6) + 8
    rw = cw(6) - 8
    p1 = P(IMG("crop", "budget.png"), rx, EV_Y, rw, 132, "Budget 30 USD: cảnh báo 50%, 80%, 100% và forecast 100%", name="budget")
    T(rx, p1[1] + p1[3] + 4, rw, 24, "Budget: cảnh báo 50%, 80%, 100% và forecast", color=SUB, size=16, name="cap2")
    p2 = P(IMG("crop", "sql-free.png"), rx, p1[1] + p1[3] + 40, rw, 96, "SQL free offer: gói miễn phí, còn 82,953 vCore-giây", name="sqlfree")
    T(rx, p2[1] + p2[3] + 4, rw, 24, "SQL free offer: còn 82,953 vCore-giây", color=SUB, size=16, name="cap3")
    T(M, EV_B - 16, CW, 16, "Cost Management ~00:40 ngày 24/11/2026; chưa gồm buổi quay demo (số trễ 8–24 giờ). Ảnh gốc: docs/images/. Số liệu: docs/son-report.md mục 2.", size=12, color=SUB)


@builder(44)
def s44():
    new_slide(44, "Bảo mật theo quyền tối thiểu: không mật khẩu SQL, mỗi bên một quyền, secret không nằm trong Git")
    lw = cw(8)
    rows = [("Không mật khẩu SQL", "SQL và Synapse chỉ đăng nhập Entra ID. Stream Analytics ghi vào SQL bằng managed identity.", "managed_identity"),
            ("Quyền tối thiểu", "Event Hubs: policy chỉ gửi, policy chỉ nghe. Grafana: tài khoản chỉ đọc. Thành viên: đọc Blob data lake.", "resource_group"),
            ("Secret ngoài Git", "Chỉ ở file cấu hình riêng và app settings. CI dùng OIDC. Power BI giới hạn xem bằng RLS.", "key_vault")]
    rh = 88
    for i, (h1, tx, ic) in enumerate(rows):
        y = EV_Y + i * (rh + 8)
        card(M, y, lw, rh, name=f"sc{i}")
        AZ(ic, M + 12, y + 24, 40, f"si{i}")
        T(M + 64, y + 6, lw - 76, 28, h1, size=20, font=FS, color=BLUE, name=f"sh{i}")
        T(M + 64, y + 32, lw - 76, 54, tx, size=18, name=f"st{i}")
        reveal(f"sc{i}", f"si{i}", f"sh{i}", f"st{i}")
    p = P(IMG("crop", "iam-rg.png"), cx(8), EV_Y, cw(4), 236, "Quyền trên resource group: mỗi người một vai trò (đã che email)", name="iam")
    T(cx(8), p[1] + p[3] + 6, cw(4), 24, "Quyền trên resource group", size=16, color=SUB)
    T(M, EV_B - 32, CW, 32, "Trung thực về giới hạn: Event Hubs dùng SAS tách hai policy, Stream Analytics → Storage dùng account key (docs/architecture.md, mục D). Nguồn: docs/son-report.md mục 4.", size=12, color=SUB)


@builder(45)
def s45():
    new_slide(45, "Demo: sự cố thật và 3 kịch bản gian lận đều được báo về điện" + NB + "thoại", transition="fade-400")
    ph = EV_B - EV_Y - 24
    px, _, pw, _ = P(IMG("demo-layout.png"), M, EV_Y, ph * 16 / 9, ph, "Bố cục 5 cửa sổ buổi demo: Grafana, Telegram, Power BI, Stream Analytics, producer")
    T(M, EV_B - 16, CW, 16, "Replay sự cố thật 14/11/2019 + 3 kịch bản gian lận · quay ngày 24/11/2026 · video mở từ file riêng", size=12, color=SUB)
    x = px + pw + 24
    w = M + CW - x
    chip("Video demo · 3:01", x, EV_Y, w, 40, size=24)
    T(x, EV_Y + 64, w, 200, [{"text": "{{red|Sự cố thanh toán}}: cảnh báo sau khoảng 2 phút", "size": 20}, "Bot, săn voucher, sai giá: cũng được báo về Telegram"], before=8)


@builder(46)
def s46():
    new_slide(46, "5 tuần, 70 issue, 41 pull request: mọi thay đổi vào main bắt buộc qua PR và CI", transition="fade-400")
    lw = cw(4)
    P(IMG("crop", "github-board.png"), M, EV_Y, lw, CH - 24, "Bảng công việc GitHub Project: 63 issue ở cột Done, 7 đang làm")
    rx = cx(4) + 8
    rw = cw(8) - 8
    P(IMG("crop", "github-ruleset.png"), rx, EV_Y, rw, 180, "Ruleset main-protection: bắt buộc pull request, status check, chặn force push")
    stats = [("70", "issue, 63 đã đóng"), ("41", "pull request"), ("4", "người, mỗi người một quyền")]
    sw = (rw - 2 * G) / 3
    for i, (a, b_) in enumerate(stats):
        T(rx + i * (sw + G), EV_Y + 196, sw, 96, [{"text": a, "size": 44, "bold": True, "color": BLUE}, {"text": b_, "size": 18, "color": SUB}])
    T(M, EV_B - 16, CW, 16, "Số issue và PR lúc chốt báo cáo (docs/son-report.md). Issue trễ giữ nguyên milestone cũ làm minh chứng tiến độ.", size=12, color=SUB)


@builder(47)
def s47():
    new_slide(47, "Hệ thống báo sự cố 18:10 về điện thoại sau khoảng 2 phút, với chi phí 2.14 USD", transition="fade-400")
    vp = (cx(8), EV_Y, cw(4), 160)
    zoom_pic(IMG("arch", "architecture.png"), tuple(int(v * 3.228) for v in (60, 90, 1950, 1040)), vp, "!!arch", "Kiến trúc hệ thống thu nhỏ")
    masks(*vp)
    B(*vp, line=LINE_D, lw=1.5)
    T(cx(8), EV_Y + 168, cw(4), 28, "Sơ đồ kiến trúc đầy đủ có trong báo cáo", size=14, color=SUB)
    rows = [("Đạt", NAVY, "Sự cố thật báo sau ~2 phút · luật 1–3 đúng 100% trên kịch bản có nhãn (mẫu nhỏ) · 2.14 USD cho cả đồ án"),
            ("Chưa đạt", RED, "Luật 4 chưa bắt mức giảm vừa phải · chưa đo trực tiếp độ trễ end-to-end"),
            ("Tiếp theo", NAVY, "Chỉnh ngưỡng luật 4 · thay Power BI real-time trước 2027")]
    lw = cw(8)
    for i, (h1, col, tx) in enumerate(rows):
        y = EV_Y + i * 92
        card(M, y, lw, 84, name=f"rr{i}")
        T(M + 16, y + 6, lw - 32, 28, h1, size=20, font=FS, color=col, name=f"rh{i}")
        T(M + 16, y + 34, lw - 32, 48, tx, size=18, name=f"rt{i}")
        reveal(f"rr{i}", f"rh{i}", f"rt{i}")
    chip("Cảm ơn thầy và các bạn · Q&A", M, EV_Y + 280, CW, 40, size=26, name="qa")
    reveal("qa")
