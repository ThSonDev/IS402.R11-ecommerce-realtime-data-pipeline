# Hướng dẫn thiết kế slide (cho session claude-slides)

Nội dung lấy từ `slides/SLIDES.md`. File này quy định **cách trình bày**, quy trình làm và cách kiểm tra.

## Đã chốt với Sơn

| Mục | Quyết định |
|---|---|
| Nền | **Sáng** (phòng học bật đèn khi chiếu) |
| Lời nói | Tách ra `slides/SCRIPT.md` theo người nói, đồng thời chép vào **Speaker Notes** từng slide |
| Video demo | **Mở file riêng**, không nhúng. Slide 21 chỉ có ảnh tĩnh `slides/img/demo-layout.png` và dòng "Video demo · 3:01" |
| Logo | Chỉ ở **bìa**: logo UIT + logo Khoa HTTT (`slides/img/logo/khoa-httt.png`, 2400×2400 nền trong). Logo UIT: `slides/img/logo/uit.png` (2535×2048 nền trong, Sơn cung cấp). Không lấy logo từ nguồn khác |
| Font | Segoe UI cho chữ, Consolas cho code, tên bảng, lệnh, mã |
| Khổ | 16:9 (13.333 × 7.5 in) |

## 5 nguyên tắc

1. **Mỗi slide một câu khẳng định.** Tiêu đề là một câu nói lên kết luận, không phải tên chủ đề. Viết "Đơn mua về 0 lúc 18:10, lượt xem vẫn chạy" thay cho "EDA dữ liệu". Tiêu đề tối đa 2 dòng. Cơ sở: cách assertion-evidence của Michael Alley; người xem hiểu và nhớ tốt hơn kiểu tiêu đề chủ đề cộng gạch đầu dòng ([Penn State](https://writing.engr.psu.edu/research.html)).
2. **Bằng chứng cho câu khẳng định:** ảnh chụp thật, biểu đồ từ dữ liệu thật, số có nguồn trong repo (xem mục "Nguồn số liệu" cuối `SLIDES.md`). Câu nào không có bằng chứng thì sửa câu hoặc bỏ slide.
3. **Một hệ thiết kế cho mọi slide:** màu, font và lưới như bên dưới, không có ngoại lệ tùy hứng.
4. **Chữ trên slide chỉ là nhãn, lời giải thích nằm ở kịch bản.** Không đặt đoạn văn lên slide. Chữ trên slide không lặp nguyên văn lời nói (nguyên tắc redundancy của Mayer). Ngoại lệ: một nhãn ngắn đặt ngay cạnh phần hình nó chỉ vào.
5. **Bỏ được mà không mất ý thì bỏ** (nguyên tắc coherence của Mayer). Mỗi slide chỉ nhấn **1 chỗ** bằng màu đỏ, chữ đậm hoặc mũi tên (nguyên tắc signaling). Nguồn: [tóm tắt của Mayer](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf).

Kiểm tra nhanh: mỗi slide phải đọc hiểu được trong **3 giây** (glance test). Không được thì cắt bớt.

## Màu (60 · 30 · 10)

Nền cộng 3 màu, mỗi màu có một nghĩa cố định:

| Tỉ lệ | Tên | Hex | Tương phản trên nền | Dùng cho |
|---|---|---|---|---|
| 60 | Nền | `#F7F7F4` | | Nền mọi slide (trắng ngà, đỡ chói hơn trắng tinh khi chiếu) |
| 30 | Navy | `#0F2742` | 14.08:1 | Chữ, tiêu đề, khung, đường kẻ |
| 10 | Xanh dữ liệu | `#0063B1` | 5.72:1 | Luồng dữ liệu, hệ thống chạy đúng, số liệu bình thường |
| nhấn | Đỏ cảnh báo | `#C4262E` | 5.34:1 | **Chỉ** dành cho sự cố, gian lận, cảnh báo, hạn chế |

- Màu đỏ hiếm thì mới có sức nặng: không dùng đỏ để trang trí.
- Được dùng **sắc nhạt của chính 3 màu trên**: chữ phụ navy `#586577` (5.52:1), đường kẻ hoặc nền khung navy 8–12%, nền ô số liệu xanh 8%. **Không thêm màu mới.**
- Chữ trắng chỉ đặt trên nền xanh (6.14:1) hoặc đỏ (5.73:1).
- Tương phản tối thiểu 4.5:1 cho mọi chữ.
- Ảnh chụp màn hình giữ màu gốc. Grafana và Telegram nền tối thì đặt trong khung có viền navy 10% để không lạc trên nền sáng.

## Chữ

| Vai trò | Font | Cỡ |
|---|---|---|
| Tiêu đề khẳng định | Segoe UI Semibold | 32 pt, tối đa 2 dòng |
| Số lớn (big number) | Segoe UI Bold | 72–96 pt |
| Nội dung, nhãn | Segoe UI | ≥ 20 pt |
| Code, tên bảng, lệnh | Consolas | ≥ 18 pt |
| Nguồn, chú thích ảnh | Segoe UI | 12 pt, màu chữ phụ |

- Cỡ tối thiểu theo khuyến nghị của [Microsoft](https://support.microsoft.com/office/tips-for-creating-and-delivering-an-effective-presentation-f43156b0-20d2-4c51-8345-0c337cefb88b) (≥ 18 pt). Riêng nguồn 12 pt vì chỉ cần đọc khi có người hỏi.
- Không viết hoa cả câu, không gạch chân, không dùng chữ nghiêng để nhấn.
- Định dạng số: `,` hàng nghìn, `.` thập phân (`67,501,979`, `1.5`), kể cả trong biểu đồ.
- Máy chiếu chạy Windows nên có sẵn Segoe UI. Nếu trình chiếu từ máy khác thì xuất thêm PDF dự phòng.

## Lưới và khoảng trắng

- Lề 0.6 in cả 4 cạnh. Lưới 12 cột, gutter 0.25 in.
- Đơn vị khoảng cách **8 pt**. Mọi khoảng cách là bội số của 8 (8, 16, 24, 32, 48), không có số lẻ.
- **Vị trí cố định trên mọi slide:**
  - tiêu đề: cùng tọa độ và cùng độ rộng;
  - vùng bằng chứng: từ dưới tiêu đề 24 pt tới trên chân trang 16 pt;
  - chân trang: tên phần · người nói (trái), số trang (phải), 12 pt.
- Khoảng trắng chia đều: các nhóm cùng cấp cách nhau bằng nhau, các phần tử căn theo cột lưới. Khoảng trống nào cũng phải giải thích được bằng lưới.
- Mỗi slide một điểm nhìn chính. Ảnh lớn thì chữ đi kèm tối đa 3 nhãn ngắn.

## Bố cục mẫu (layouts)

Chỉ dùng các mẫu sau, nếu cần thêm thì ghi lý do vào file này:

1. **Bìa:** logo UIT + Khoa HTTT, môn và lớp, GVHD, đề tài gốc (chữ nhỏ), đề tài của nhóm (lớn), bảng 4 thành viên + MSSV.
2. **Mở phần:** tên phần + người nói, dùng ở slide đầu mỗi phần hoặc thay bằng chip tên người nói ở chân trang. Chọn một cách rồi dùng thống nhất.
3. **Khẳng định + bằng chứng toàn khổ:** ảnh hoặc biểu đồ chiếm vùng bằng chứng.
4. **Khẳng định + bằng chứng 8/4:** hình 8 cột, 2–3 nhãn ngắn 4 cột.
5. **Số lớn:** 1–3 con số, mỗi số kèm 1 dòng nghĩa.
6. **Bảng:** tối đa 5 hàng × 4 cột, đường kẻ ngang mảnh, không kẻ dọc.

## Hình

- **Biểu đồ** `eda-*.png` và `benchmark-*.png` đang dùng màu cũ (`#dc2626`, `#2563eb`), cần vẽ lại theo bảng màu và font ở trên.
  - Script và dữ liệu: `C:\Users\BLC1\AppData\Local\Temp\claude\524731f0bc9ccdb6\cfc650e1-1817-493b-a026-9aaa7c39383a\scratchpad\plot.py` (đối số: thư mục CSV, thư mục ra) và thư mục CSV `...\scratchpad\charts\` (`hourly.csv`, `incident.csv`).
  - Chép sang scratchpad của session claude-slides rồi chạy bằng Python hệ thống (có matplotlib 3.11.2). **Không** cài matplotlib vào `.venv`.
  - Bỏ tiêu đề trong ảnh (tiêu đề khẳng định đã nằm trên slide), nền trong suốt hoặc `#F7F7F4`.
- **Ảnh chụp:** crop đúng phần chứng minh câu khẳng định, không để thừa thanh công cụ.
  - Ảnh Job diagram có chữ "Stopped": cắt hoặc che.
  - Thiếu ảnh trang dataset Kaggle (slide 9): nhờ Sơn chụp, hoặc dùng logo cùng tên dataset và đường dẫn.
- **Ảnh và icon mở trên mạng (khuyến khích, nhưng phải mang nghĩa, không trang trí):**
  - **Icon dịch vụ Azure:** [Azure Architecture Icons](https://learn.microsoft.com/azure/architecture/icons/) chính thức của Microsoft (theo điều khoản trên trang đó, dùng cho sơ đồ kiến trúc).
  - **Icon khái niệm** (cảnh báo, điện thoại, đồng hồ, giỏ hàng): [Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons) (MIT), hợp với Segoe UI. Dùng nét outline, tô bằng 3 màu trong bảng.
  - **Logo sản phẩm** (Power BI, Grafana, Telegram, Kafka, Terraform, GitHub): chỉ lấy từ trang brand chính thức của từng hãng, dùng đúng mục đích nhận diện.
  - **Ảnh minh họa bối cảnh** (cửa hàng điện tử, mùa sale): [Unsplash](https://unsplash.com/license) hoặc [Pexels](https://www.pexels.com/license/), tối đa 1–2 ảnh cho cả bộ slide, ở phần mở đầu.
  - Mọi ảnh lấy từ mạng: tải vào `slides/img/web/`, ghi vào bảng **"Nguồn hình ngoài"** cuối file này (file, URL, giấy phép). Không rõ giấy phép thì không dùng.

## Kịch bản

- `slides/SCRIPT.md` tạo từ mục **Nói** của `SLIDES.md`, chia theo người nói. Mỗi slide ghi số slide, thời lượng ước tính và 2–4 ý.
- Viết như người nói chuyện: câu ngắn, không đọc số dài, làm tròn khi nói ("khoảng 2 phút").
- Câu chuyển giữa hai người nói ghi rõ ở cuối phần trước.
- Chép đúng nội dung đó vào Speaker Notes.
- Tổng thời lượng nói cộng video phải ≤ 15 phút.

## Được sửa nội dung

Thiết kế có thể làm lộ ra chỗ thừa hoặc thiếu, nên được phép:
- đổi câu, gộp, tách, bỏ slide (giữ ≤ 25);
- thêm chi tiết có nguồn trong repo.

Mọi thay đổi phải ghi ngược vào `SLIDES.md` và `SCRIPT.md` để 3 file luôn khớp. Số mới phải kèm nguồn (file trong `docs/`), **không đoán số**.

## Quy trình

1. Dựng bằng **officecli** cùng một script Python sinh pptx từ cấu hình (màu, font, lưới khai báo một chỗ).
   - Sửa nhỏ thì sửa script hoặc officecli rồi build lại, không chỉnh tay từng slide.
   - File ra: `slides/IS402-R11-megasale.pptx` và một bản PDF.
2. Render từng slide ra PNG để tự xem trước khi gửi review.
3. **Cửa review**, chạy sau mỗi phần (5 phần) và sau bản hoàn chỉnh: một subagent sạch (Sonnet 5.5) nhận file này cùng các PNG.
   - Kiểm gắt theo checklist bên dưới, trả danh sách lỗi theo số slide, xếp nặng → nhẹ.
   - Sửa hết rồi review lại, tới khi không còn lỗi nặng.
4. Báo cloud-leader: đường dẫn pptx/PDF/PNG và kết quả review cuối. Cloud-leader duyệt lần cuối trước khi báo Sơn.
5. **Không** commit hoặc push. Sơn tự làm.

### Checklist review

- [ ] Tiêu đề mọi slide là câu khẳng định, ≤ 2 dòng, đọc hiểu trong 3 giây.
- [ ] Mỗi câu khẳng định có bằng chứng thật trên slide. Số trên slide khớp `SLIDES.md` và nguồn trong `docs/`.
- [ ] Không có đoạn văn. Không quá 3 nhãn cạnh một hình lớn.
- [ ] Chỉ có nền và 3 màu (cùng sắc nhạt của chúng). Đỏ chỉ ở sự cố, gian lận, hạn chế. Mỗi slide tối đa 1 chỗ nhấn.
- [ ] Tương phản chữ ≥ 4.5:1. Cỡ chữ đúng bảng (trừ nguồn 12 pt).
- [ ] Tiêu đề, vùng bằng chứng, chân trang đúng vị trí trên mọi slide. Khoảng cách là bội số 8 pt và đều nhau. Không chữ nào chạm lề hoặc tràn khung.
- [ ] Ảnh nét (không vỡ khi chiếu full HD), crop gọn, không lộ chữ "Stopped", taskbar hay thông tin cá nhân.
- [ ] Định dạng số đúng (`,` nghìn, `.` thập phân), tiếng Việt đủ dấu, không lỗi chính tả.
- [ ] Ảnh ngoài có trong bảng nguồn và có giấy phép rõ.
- [ ] Mỗi slide có Speaker Notes, khớp `SCRIPT.md`. Tổng thời lượng ≤ 15 phút.
- [ ] Không có key, token, connection string, email cá nhân trên slide hoặc trong ảnh.

## Nguồn hình ngoài

| File | URL nguồn | Giấy phép |
|---|---|---|
| `img/web/<tên>-<màu>.svg` (bot, ticket_diagonal, tag_error, payment, alert, data_bar_vertical, lock_closed, checkmark_circle, timer, money; gốc ở `tools/icons_src/`, tô lại 3 màu bằng `tools/prep_images.py`) | https://github.com/microsoft/fluentui-system-icons (thư mục `assets/<Tên icon>/SVG/ic_fluent_<tên>_24_regular.svg`) | MIT |

| `img/azure/*.svg` + `.png` (Event Hubs, Stream Analytics, Synapse, Functions, SQL Database, Storage Accounts, Cost Management, Budgets, Managed Identities, Resource Groups, Monitor, Key Vaults) | Bộ Azure Architecture Icons chính thức: https://learn.microsoft.com/azure/architecture/icons/ (zip `Azure_Public_Service_Icons_V23.zip` ở `arch-center.azureedge.net/icons/`; trích bằng `tools/extract_azure_icons.py`, rasterize bằng `tools/svg_to_png.py`) | Điều khoản trên trang Microsoft: dùng trong sơ đồ kiến trúc, không sửa hình |
| `img/logos/*.svg` + `.png` (Power BI, Grafana, Telegram, Terraform, GitHub, GitHub Actions, Python, Kaggle, Apache Kafka) | Simple Icons: https://github.com/simple-icons/simple-icons (tải từ cdn.jsdelivr.net, tô màu thương hiệu bằng `tools/prep_logos.py`) | CC0 cho file SVG. Logo thuộc nhãn hiệu của từng hãng, chỉ dùng để nhận diện, không ngụ ý chứng thực |
| `img/arch/architecture.png` | Xuất từ `docs/architecture.drawio.svg` (hình nhóm tự vẽ) bằng draw.io desktop `-x -f png -b 10 -s 3` | Của nhóm |

Không dùng ảnh minh họa Unsplash/Pexels và không dùng logo hãng (Power BI, Grafana, ...): không có chỗ ảnh đó mang nghĩa.

## Ghi chú khi dựng (24/11)

- **Cách dựng (v1, đã lưu ở `temp/slides-old/`):** bản 25 slide đầu; bản hiện hành dựng như mục "Bản 2" bên dưới. Chuẩn bị ảnh: `python -I slides/tools/prep_images.py`; vẽ biểu đồ: `python -I slides/tools/plot_charts.py slides/tools/charts slides/img/charts`.
- **Mở phần:** dùng chip tên phần + người nói ở chân trang (bên trái), không có slide mở phần riêng.
- **Bảng** dựng bằng text box + đường kẻ mảnh (không dùng bảng native) để hàng không tự giãn khi chữ xuống dòng.
- **Số lớn:** 72 pt ở slide 11; ở các khối số trong bố cục 8/4 hoặc 3 cột dùng 32–54 pt (vẫn Segoe UI Bold).
- **Sơ đồ dựng trực tiếp** (6, 7, 13, 14) thay cho ảnh: `architecture.drawio.svg` và ảnh Job diagram quá dày để đọc ở cỡ slide.
- **Ảnh chụp đã xử lý** (`img/crop/`): che email ở `iam-rg`, bỏ số liệu cũ/email ở `budget`, cắt thanh cuộn ở Job diagram, cắt banner đỏ "visual being retired" ở trang 3 Power BI.
- Biểu đồ mới ở `img/charts/` (3 file); `img/eda-*.png`, `img/benchmark-*.png` cũ không còn dùng.

## Bản 2 (24/11): làm giàu, Morph và hiệu ứng

Theo `temp/slides-v2-brief.md`. Dựng bằng `slides/tools/render.sh` (thư viện `deck2.py`, các phần `v2_p1.py`, `v2_p23.py`, `v2_p4.py`, `v2_p5.py`, `v2_p6.py`, lời nói `notes2*.py`, lời nói bản rút gọn `notes3.py`). Ra `IS402-R11-megasale.pptx`, `.pdf`, `png/`, `SCRIPT.md`.

- **Giữ nguyên** nền sáng, bảng màu, font, lưới. Thêm: **panel navy** (`0F2742`) cho đoạn code Consolas, chữ trên panel là trắng hoặc sắc nhạt của xanh `9CC4EA` (từ khóa) và của navy `A7B2C0` (chú thích), tương phản ≥ 8:1. Đỏ nhạt `F2B8BB` cho nhãn trên panel navy.
- **Chữ:** nội dung ≥ 20 pt trừ nhãn 16–18 pt trong callout bốn ý, code 14–18 pt, dòng nguồn 12 pt. Đường kẻ ≥ 1.5 pt (vì chia sẻ màn hình, nén hình làm mất nét mảnh).
- **Callout bốn ý** cho slide dashboard: LÀ GÌ · AI XEM · CÂU HỎI · INSIGHT (nhãn 16 pt xanh, nội dung 20 pt).
- **Icon dịch vụ** là hình tô sẵn trong shape (picture fill) để animation được; icon khái niệm Fluent cũng được rasterize (`img/web/*.png`).
- **Morph zoom (giữ bố cục):** ảnh được đặt tên `!!ten` ở slide A và slide B, slide B phóng ảnh quá khổ để vùng cần xem lấp đầy khung (viewport); bốn tấm nền màu nền slide che phần ảnh tràn ra ngoài. Slide Morph đặt `transition=morph-700`. Mỗi bước zoom là một slide riêng nên PDF vẫn đọc được. Hàm `zoom_pic` + `masks` trong `deck2.py`. Chỉ dùng cho viewport chiếm cả slide (các tấm nền che mọi thứ vẽ trước nó).
- **Build theo click:** `reveal(...)` thêm hiệu ứng fade 400 ms, phần tử đầu theo click, các phần tử sau cùng lúc. officecli chỉ gắn animation cho shape (không cho picture, connector), nên mũi tên động dùng shape mũi tên (`HARROW`), icon dùng shape có picture fill.
- **Transition mặc định** fade 400 ms; Morph 700 ms.
- **Kiểm chứng chuyển động:** `tools/export_video.ps1` (PowerPoint `CreateVideo` trên bản sao, bỏ animation click, mỗi slide 4 giây) rồi `tools/morph_check.py` tách khung; ảnh kiểm trong `slides/morph-check/`. Video xuất bằng PowerPoint thỉnh thoảng có một khung ngả vàng ở chỗ chuyển (chỉ thấy trong video xuất, chưa rõ nguyên nhân).

- **Không có đường dẫn và tên nội bộ trên slide (24/11):** không ghi `docs/...`, `CLAUDE.md`, tên script hay workflow, tên resource, tên output hay policy, "mục x.y", số issue, kích thước ảnh, tên người chụp. Thay bằng chữ có nghĩa với người xem. Dòng nguồn (12 pt) chỉ giữ nguồn ngoài (REES46/Kaggle, Microsoft Learn, Azure Retail Prices API, Cost Management) và hoàn cảnh đo (ngày đo, cấu hình, số lần). Code và cấu hình dùng làm bằng chứng (slide 14, 15, 19) được giữ. Đường dẫn nguồn nằm trong Speaker Notes (cuối mỗi slide, mục "Nguồn tra cứu trong repo") và trong `SLIDES.md`; cơ chế ở `tools/src_map.py` (văn bản gốc → văn bản cho người xem).
- **Đánh số hình và bảng (rubric 5):** dòng nguồn của slide có ảnh hoặc biểu đồ được đánh "Hình n.", slide có bảng "Bảng n.", đánh liên tục cả bộ bằng script (`TABLE_IDS`, `FIG_IDS` trong `deck2.py`). Slide chèn giữa hai slide dùng id số lẻ (17.3, 17.6, 24.6, 40.5, 43.5, 47.5).
- **Tệp hiện hành (chỉ một bộ):** `IS402-R11-megasale.pptx`, `.pdf`, `SCRIPT.md`, `SLIDES.md`, `png/`. Mỗi lần dựng lại ghi đè PDF và PNG, không để bản cũ cạnh; bản cũ cất ở `temp/slides-old/` (gitignored).
- **Đánh số trang:** nhiều slide vật lý cùng một nội dung (các bước Morph, zoom hoặc animation tách slide) mang **cùng một số trang**; số chỉ tăng khi sang nội dung mới. Bộ 33 slide hiện không có slide nào như vậy, nên số trang = thứ tự slide.
