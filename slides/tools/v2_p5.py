"""Deck v2, part 5 (Tuấn: Power BI, slides 33-40)."""

from deck2 import (
    AZ,
    BLUE,
    CW,
    DOC,
    EV_B,
    EV_Y,
    FL,
    FS,
    HARROW,
    IMG,
    LG,
    LINE_D,
    NAVY,
    RED,
    SUB,
    TINT_R,
    B,
    G,
    M,
    P,
    T,
    badge,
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
VP = (cx(0), EV_Y, cw(8), CH - 24)


def points(x, y, w, items, names, step=78):
    """4 ideas: label (16pt) + text (20pt)."""
    for i, (lb, tx) in enumerate(items):
        T(x, y + i * step, w, step - 2, [{"text": lb, "font": FS, "color": BLUE, "size": 16}, {"text": tx, "size": 20}], name=names[i])


@builder(33)
def s33():
    new_slide(33, "Power BI có ba nguồn dữ liệu và hai loại báo cáo")
    sw, sh = cw(4), 84
    srcs = [("stream_analytics", "Streaming dataset", "KPI mỗi phút"), ("synapse", "Synapse gold", "star schema, lịch sử"), ("sql_database", "Azure SQL", "bảng cảnh báo thật")]
    for i, (ic, h1, h2) in enumerate(srcs):
        y = EV_Y + i * (sh + 16)
        card(M, y, sw, sh, name=f"src{i}")
        AZ(ic, M + 12, y + 22, 40, f"si{i}")
        T(M + 64, y + 8, sw - 76, sh - 16, [{"text": h1, "font": FS}, {"text": h2, "color": SUB, "size": 18}], valign="m", name=f"st{i}")
    ox = cx(5)
    ow = cw(4)
    T(ox, EV_Y, ow, sh, [{"text": "Dashboard real-time", "font": FS, "color": "FFFFFF"}, {"text": "tile ghim lên, cập nhật mỗi phút", "color": "FFFFFF", "size": 18}],
      fill=BLUE, valign="m", geom="roundRect", adj="adj:val 8000", lc=12, name="dash")
    T(ox, EV_Y + sh + 16, ow, 2 * sh + 16, [{"text": "Báo cáo lịch sử 4 trang", "font": FS, "color": "FFFFFF"}, {"text": "slicer dùng chung, điều hướng giữa trang", "color": "FFFFFF", "size": 18}],
      fill=BLUE, valign="m", geom="roundRect", adj="adj:val 8000", lc=12, name="rep")
    HARROW(M + sw + 2, EV_Y + sh / 2, ox - 2, name="a0")
    HARROW(M + sw + 2, EV_Y + sh + 16 + sh / 2, ox - 2, name="a1")
    HARROW(M + sw + 2, EV_Y + 2 * (sh + 16) + sh / 2, ox - 2, name="a2")
    ax = cx(10) - 8
    LG("powerbi", ax + 16, EV_Y + 36, 56, "ic_pbi")
    T(ax - 4, EV_Y + 100, cw(2) + 24, 120, [{"text": "Power BI App", "font": FS}, {"text": "RLS 6 vai trò, mobile", "color": SUB, "size": 18}], align="c", name="app")
    HARROW(ox + ow + 2, EV_Y + sh + 16 + sh + 8, ax - 4, name="a3")
    T(M, EV_B - 16, CW, 16, "Nguồn: dashboards/powerbi/METRICS.md mục 1. Giờ trong dữ liệu là UTC (giờ Việt Nam = UTC + 7).", size=12, color=SUB)
    reveal("src0", "si0", "st0")
    reveal("a0", "dash")
    reveal("src1", "si1", "st1", "src2", "si2", "st2")
    reveal("a1", "a2", "rep")
    reveal("a3", "ic_pbi", "app")


@builder(34)
def s34():
    new_slide(34, "Dashboard real-time: KPI lên Power BI mỗi phút, không cần bấm làm mới")
    path = DOC("img", "tuan-realtime-web-2-sau.jpg")
    vp = (cx(0), EV_Y, cw(8), CH - 64)
    zoom_pic(path, (0, 110, 1060, 740), vp, "!!rt", "Dashboard real-time: tổng số đơn, tổng GMV, GMV theo sàn, số đơn theo phút")
    masks(*vp)
    B(*vp, line=LINE_D, lw=1.5)
    T(M, EV_Y + CH - 56, cw(8), 32, "{{red|Ngừng 31/10/2027}}: Power BI real-time streaming", size=20, valign="m", name="retire")
    names = [f"p{i}" for i in range(4)]
    points(cx(8), EV_Y, cw(4), [("LÀ GÌ", "Tổng đơn, tổng GMV, GMV theo sàn, đơn theo phút"), ("AI XEM", "Kinh doanh, lúc sale đang chạy"),
                                 ("CÂU HỎI", "Sale đang chạy thế nào ngay lúc này?"), ("INSIGHT", "Đơn 10.515K → 10.633K khi producer chạy")], names)
    for n_ in names:
        reveal(n_)
    reveal("retire")
    T(M, EV_B - 16, CW, 16, "Ảnh chụp 23/11/2026. Nguồn: dashboards/powerbi/METRICS.md mục 4.", size=12, color=SUB)


def _hub_thumbs(selected=None, zoom=None, vp=VP):
    """4 report-page thumbnails in a 2x2 grid inside the viewport; the selected one is drawn zoomed on top (same !!name)."""
    paths = [DOC("img", "tuan-trang1.jpg"), DOC("img", "tuan-trang2.jpg"), IMG("crop", "trang3.png"), DOC("img", "tuan-trang4.jpg")]
    cellw = (vp[2] - G) / 2
    cellh = (vp[3] - G) / 2
    for i in range(4):
        if selected == i + 1:
            continue
        x = vp[0] + (i % 2) * (cellw + G)
        y = vp[1] + (i // 2) * (cellh + G)
        P(paths[i], x, y, cellw, cellh, f"Trang {i + 1} của báo cáo Power BI", frame=False, name=f"!!pg{i + 1}")
    if selected:
        region, = [zoom]
        zoom_pic(paths[selected - 1], region, vp, f"!!pg{selected}", f"Trang {selected} của báo cáo Power BI")
        masks(*vp)
        B(*vp, line=LINE_D, lw=1.5)


@builder(35)
def s35():
    new_slide(35, "Báo cáo lịch sử 4 trang, mỗi trang trả lời một nhóm câu hỏi", transition="fade-400")
    _hub_thumbs()
    names = ["t1", "t2", "t3", "t4"]
    titles = ["Tổng quan", "Sản phẩm và danh mục", "Sàn và tỉnh", "Gian lận và sự cố"]
    for i, t_ in enumerate(titles):
        y = EV_Y + i * 56
        badge(i + 1, cx(8), y + 8, 32, fill=RED if i == 3 else BLUE, name=f"b{i + 1}")
        T(cx(8) + 44, y, cw(4) - 44, 48, t_, valign="m", font=FS if i == 3 else "Segoe UI", name=names[i])
    p = P(IMG("crop", "nav-mobile.png"), cx(8), EV_Y + 4 * 56 - 4, cw(4), 80, "Hàng nút điều hướng giữa 4 trang của báo cáo", name="nav")
    T(cx(8), p[1] + p[3] + 2, cw(4), 20, "Nút điều hướng 4 trang", color=SUB, size=14)
    T(M, EV_B - 16, CW, 16, "Ảnh chụp 23/11/2026 (Tuấn). Đọc từ Synapse (mô hình sao) và bảng cảnh báo Azure SQL. Nguồn: dashboards/powerbi/METRICS.md mục 3.", size=12, color=SUB)


PAGES = {
    36: (1, (0, 0, 780, 396), "Trang 1 Tổng quan: GMV, số đơn, giá trị mỗi đơn, tỷ lệ chuyển đổi",
         [("LÀ GÌ", "4 thẻ KPI, GMV và đơn theo ngày, GMV theo sàn"), ("AI XEM", "Giám đốc, bộ phận kinh doanh"),
          ("CÂU HỎI", "Bán được bao nhiêu, ngày nào, ở sàn nào?"), ("INSIGHT", "Shopee chiếm khoảng 60% GMV (36 trên 59 tỷ)")]),
    37: (2, (0, 0, 800, 406), "Trang 2 Sản phẩm và danh mục: tiền đến từ ngành hàng và thương hiệu nào",
         [("LÀ GÌ", "GMV theo danh mục, top 10 brand, top 10 sản phẩm"), ("AI XEM", "Kinh doanh, người phụ trách hàng"),
          ("CÂU HỎI", "Tiền đến từ ngành hàng, thương hiệu nào?"), ("INSIGHT", "Electronics 30.7 tỷ; Apple ~20 tỷ, Samsung ~8 tỷ")]),
    38: (3, (0, 45, 1000, 553), "Trang 3 Sàn và tỉnh: bản đồ GMV theo tỉnh và bảng theo sàn, miền",
         [("LÀ GÌ", "Bản đồ GMV theo tỉnh, bảng GMV sàn × miền"), ("AI XEM", "Quản lý từng sàn, quản lý từng miền"),
          ("CÂU HỎI", "Vùng nào, sàn nào đang bán tốt?"), ("INSIGHT", "Miền Nam cao nhất: 15.9 tỷ; Bắc 14.7, Trung 11.4")]),
    39: (4, (0, 0, 1000, 508), "Trang 4 Gian lận và sự cố: nhãn thật đặt cạnh kết quả cảnh báo",
         [("LÀ GÌ", "Thẻ gian lận, bảng cảnh báo, so nhãn với cảnh báo"), ("AI XEM", "Đội vận hành, người chấm điểm luật"),
          ("CÂU HỎI", "Luật có bắt đúng chỗ có gian lận không?"), ("INSIGHT", "87 đơn gắn cờ (1.50%); bot ~120 đơn do 3 user")]),
}


def _make_page(n):
    sel, region, title, items = PAGES[n]
    new_slide(n, title, transition="morph-700")
    _hub_thumbs(selected=sel, zoom=region)
    names = [f"pt{i}" for i in range(4)]
    points(cx(8), EV_Y, cw(4), items, names)
    for nm in names:
        reveal(nm)
    T(M, EV_B - 16, CW, 16, "Ảnh chụp 23/11/2026 (Tuấn). Nguồn: dashboards/powerbi/METRICS.md mục 3 và 5, docs/tuan-report.md.", size=12, color=SUB)


for _n in PAGES:
    builder(_n)(lambda n=_n: _make_page(n))


@builder(40)
def s40():
    new_slide(40, "Một báo cáo, 6 vai trò: mỗi người chỉ thấy phần của mình")
    rw = cw(6)
    _, py, _, ph = P(IMG("crop", "rls-shopee.png"), M, EV_Y, rw, 190, "Báo cáo xem với vai trò Shopee: chỉ còn dữ liệu sàn Shopee", name="rls")
    roles = ["Shopee", "Lazada", "Tiki", "miền Bắc", "miền Trung", "miền Nam"]
    cwid = (rw - 2 * 12) / 3
    for i, r_ in enumerate(roles):
        chip(r_, M + (i % 3) * (cwid + 12), py + ph + 12 + (i // 3) * 40, cwid, 32, fill=BLUE if i < 3 else NAVY, size=18, name=f"role{i}")
    mx = cx(6) + 8
    P(IMG("crop", "mobile-kpi.png"), mx, EV_Y, 190, 150, "Bố cục điện thoại của báo cáo", name="mobile")
    FL("phone", "blue", mx + 8, EV_Y + 164, 32)
    T(mx + 48, EV_Y + 160, 160, 40, "Mobile", size=20, font=FS, valign="m", name="mob_t")
    tx = mx + 190 + 20
    tw = M + CW - tx
    T(tx, EV_Y, tw, 100, [{"text": "Power BI App", "font": FS, "size": 22}, {"text": "chia sẻ cho giám đốc, quản lý sàn, quản lý miền", "color": SUB, "size": 18}], name="app")
    T(tx, EV_Y + 112, tw, 108, [{"text": "Chỉ cho Viewer", "font": FS, "size": 22, "color": RED}, {"text": "quản trị vẫn thấy hết; bảng cảnh báo chưa có cột sàn", "color": SUB, "size": 18}],
      fill=TINT_R, lc=12, geom="roundRect", adj="adj:val 8000", name="limit")
    T(M, EV_B - 16, CW, 16, "Thử bằng tài khoản thật: Thắng thuộc vai trò Shopee, Minh vai trò Tiki. Nguồn: docs/tuan-report.md.", size=12, color=SUB)
    reveal(*[f"role{i}" for i in range(6)])
    reveal("mob_t")
    reveal("app")
    reveal("limit")
