
from pathlib import Path
from datetime import datetime
import streamlit as st
from PIL import Image
from ultralytics import YOLO

# =====================================
# CONFIGURATION
# =====================================

st.set_page_config(
    page_title="SMART RICE AI",
    page_icon="🌾",
    layout="wide"
)

MODEL_PATH = Path(__file__).parent / "best.pt"

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""

/* =====================================
   FIX TEXT COLOR - DARK BACKGROUND
===================================== */

/* Các thông báo info của Streamlit */
[data-testid="stAlert"] p,
[data-testid="stAlert"] div {
    color: #E2E8F0 !important;
}

/* Dòng hướng dẫn tải ảnh */
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] small {
    color: #F1F5F9 !important;
}

/* Nội dung thông báo và văn bản thường */
.stMarkdown p,
.stMarkdown li {
    color: #E2E8F0;
}

/* Nội dung lịch sử nhận diện */
.stMarkdown strong {
    color: #FFFFFF !important;
}

/* Chữ trong các hộp thông báo */
[data-testid="stAlert"] {
    background-color: #172337 !important;
    border: 1px solid #334155 !important;
    border-radius: 10px;
}

<style>
.stApp {
    background: #080D18;
    color: #FFFFFF;
}

.main .block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, label {
    color: #FFFFFF;
}

.hero {
st.markdown("""
<style>
.stApp {
    background: #080D18;
    color: #FFFFFF;
}

.main .block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, label {
    color: #FFFFFF;
}

.hero {
    background: linear-gradient(120deg, #111827, #14532d, #1d4ed8);
    padding: 38px 32px;
    border-radius: 20px;
    margin-bottom: 28px;
    border: 1px solid #2563EB;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 40px;
    font-weight: 800;
}

.hero p {
    color: #F3F4F6;
}

.section-title {
    color: #4ADE80;
    font-size: 23px;
    font-weight: 800;
    margin-top: 15px;
}

.disease-card {
    background: #111827;
    border: 1px solid #334155;
    border-left: 5px solid #22C55E;
    border-radius: 15px;
    padding: 22px;
    min-height: 135px;
}

.disease-card h3 {
    color: #4ADE80;
}

.disease-card p {
    color: #F9FAFB;
}

div.stButton > button {
    background: linear-gradient(100deg, #15803D, #2563EB);
    color: #FFFFFF !important;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 700;
}

[data-testid="stFileUploader"] {
    background: #111827;
    border: 1px dashed #3B82F6;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stFileUploader"] * {
    color: #F1F5F9 !important;
}

[data-testid="stMetric"] {
    background: #111827;
    border: 1px solid #334155;
    padding: 16px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #E5E7EB !important;
}

[data-testid="stMetricValue"] {
    color: #4ADE80 !important;
}

[data-testid="stExpander"] {
    background: #111827;
    border: 1px solid #334155;
    border-radius: 12px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #FFFFFF !important;
}

/* SỬA MÀU CHỮ THÔNG BÁO */
[data-testid="stAlert"] {
    background-color: #172337 !important;
    border: 1px solid #334155 !important;
    border-radius: 10px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div {
    color: #F1F5F9 !important;
}

/* SỬA MÀU CHỮ KHU VỰC UPLOAD */
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] section {
    color: #F1F5F9 !important;
}

/* CHỮ LỊCH SỬ */
.stMarkdown p,
.stMarkdown li,
.stMarkdown strong {
    color: #E2E8F0;
}

input, textarea {
    background: #111827 !important;
    color: #FFFFFF !important;
}

hr {
    border-color: #334155;
}

footer {
    visibility: hidden;
}

/* GIAO DIỆN ĐIỆN THOẠI */
@media (max-width: 768px) {
    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1rem;
    }

    .hero {
        padding: 24px 18px;
    }

    .hero h1, h1 {
        font-size: 28px !important;
    }

    h2 {
        font-size: 23px !important;
    }
}
</style>
""", unsafe_allow_html=True)

""", unsafe_allow_html=True)


# =====================================
# NAVIGATION
# =====================================

nav = st.radio(
    "MENU",
    [
        "🏠 Trang chủ",
        "🔍 Nhận diện",
        "📚 Cẩm nang",
        "ℹ️ Giới thiệu",
        "🕘 Lịch sử"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()


# =====================================
# HEADER
# =====================================

st.markdown("""
<div class="hero">
    <h1>🌾 SMART RICE AI</h1>
    <p>HỆ THỐNG NHẬN DIỆN BỆNH TRÊN LÁ LÚA
    BẰNG TRÍ TUỆ NHÂN TẠO</p>
    <p>Phát hiện và hỗ trợ nhận biết bệnh đạo ôn,
    bệnh đốm nâu trên lá lúa.</p>
</div>
""", unsafe_allow_html=True)


# =====================================
# LOAD MODEL
# =====================================

@st.cache_resource
def load_model():
    return YOLO(str(MODEL_PATH))

if "history" not in st.session_state:
    st.session_state.history = []

# =====================================
# PAGE 1: HOME
# =====================================

if nav == "🏠 Trang chủ":

    st.markdown(
        '<div class="section-title">🌱 Các loại bệnh có thể nhận diện</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="disease-card">
            <h3>🍂 Rice Blast</h3>
            <p><b>Bệnh đạo ôn</b></p>
            <p>Nhận diện các vùng có dấu hiệu bệnh
            đạo ôn trên lá lúa.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="disease-card">
            <h3>🌿 Brown Spot</h3>
            <p><b>Bệnh đốm nâu</b></p>
            <p>Nhận diện các vùng có dấu hiệu bệnh
            đốm nâu trên lá lúa.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("🚀 Bắt đầu sử dụng")
    st.write(
        "Chọn mục **Nhận diện** trên thanh menu để "
        "tải ảnh lá lúa và phân tích bằng AI."
    )

    if st.button("🔍 ĐẾN TRANG NHẬN DIỆN"):
        st.session_state["menu_page"] = "🔍 Nhận diện"
        st.rerun()

    # =====================================
    # DONATE - CUỐI TRANG CHỦ
    # =====================================

    st.divider()

    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#14532d,#1d4ed8);
        padding:20px;
        border-radius:15px;
        margin-bottom:20px;
        text-align:center;
    ">
        <h3>☕ ỦNG HỘ SMART RICE AI</h3>
        <p>Cảm ơn bạn đã góp phần duy trì và phát triển dự án!</p>
    </div>
    """, unsafe_allow_html=True)

    donate_col1, donate_col2 = st.columns([1, 2])

    with donate_col1:
        qr_path = Path(__file__).parent / "donate_qr.jpg"

        if qr_path.exists():
            st.image(
                str(qr_path),
                caption="Quét mã QR để ủng hộ",
                use_container_width=True
            )
        else:
            st.warning("Chưa tìm thấy ảnh donate_qr.jpg")

    with donate_col2:
        st.markdown("""
        ### 💚 Thông tin chuyển khoản

        **Ngân hàng:** MB Bank

        **Số tài khoản:** `0375563556`

        **Chủ tài khoản:** Nguyễn Duy Trường

        Cảm ơn sự ủng hộ của bạn!
        """)

# =====================================
# PAGE 2: DETECTION
# =====================================

elif nav == "🔍 Nhận diện":

    st.header("📷 NHẬN DIỆN BỆNH TRÊN LÁ LÚA")

    if not MODEL_PATH.exists():
        st.error("Không tìm thấy file best.pt!")
        st.info("Hãy đặt best.pt cùng thư mục với app.py.")

    else:
        try:
            with st.spinner("Đang tải mô hình AI..."):
                model = load_model()

            st.success("Mô hình YOLO11 đã sẵn sàng!")

            uploaded_file = st.file_uploader(
                "Chọn ảnh lá lúa cần phân tích",
                type=["jpg", "jpeg", "png"]
            )

            confidence = st.slider(
                "Ngưỡng tin cậy (Confidence)",
                min_value=0.1,
                max_value=0.9,
                value=0.25,
                step=0.05
            )

            if uploaded_file is not None:

                image = Image.open(uploaded_file).convert("RGB")

                st.subheader("Ảnh đầu vào")
                st.image(
                    image,
                    caption="Ảnh lá lúa ban đầu",
                    use_container_width=True
                )

                if st.button("🔍 PHÂN TÍCH ẢNH", type="primary"):

                    with st.spinner("AI đang phân tích ảnh..."):

                        # Giữ nguyên cách nhận diện đã kiểm tra
                        results = model.predict(
                            source=image,
                            conf=confidence,
                            imgsz=640,
                            device="cpu",
                            verbose=False
                        )

                    result = results[0]
                    st.session_state.history.append({
                        "time": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                        "rice_blast": sum(
                            1 for box in result.boxes
                            if result.names[int(box.cls[0])] == "Rice Blast"
                        ),
                        "brown_spot": sum(
                            1 for box in result.boxes
                            if result.names[int(box.cls[0])] == "Brown Spot"
                        )
                    })
                    annotated = result.plot()

                    annotated_image = Image.fromarray(
                        annotated[:, :, ::-1]
                    )

                    st.divider()
                    st.subheader("📊 KẾT QUẢ NHẬN DIỆN")

                    st.image(
                        annotated_image,
                        caption="Ảnh sau khi AI nhận diện",
                        use_container_width=True
                    )

                    counts = {
                        "Rice Blast": 0,
                        "Brown Spot": 0
                    }

                    for box in result.boxes:
                        class_id = int(box.cls[0])
                        class_name = result.names[class_id]

                        if class_name in counts:
                            counts[class_name] += 1

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Tổng vùng phát hiện",
                        len(result.boxes)
                    )

                    col2.metric(
                        "Rice Blast",
                        counts["Rice Blast"]
                    )

                    col3.metric(
                        "Brown Spot",
                        counts["Brown Spot"]
                    )

                    st.divider()
                    st.subheader("📋 Chi tiết nhận diện")

                    if len(result.boxes) == 0:
                        st.warning(
                            "Không phát hiện vùng bệnh nào. "
                            "Điều này không đảm bảo lá lúa hoàn toàn khỏe mạnh."
                        )

                    else:
                        for i, box in enumerate(
                            result.boxes,
                            start=1
                        ):
                            class_id = int(box.cls[0])
                            class_name = result.names[class_id]
                            score = float(box.conf[0]) * 100

                            st.write(
                                f"**{i}. {class_name}** — "
                                f"Độ tin cậy: **{score:.2f}%**"
                            )

            else:
                st.info(
                    "Hãy tải ảnh lá lúa lên để bắt đầu phân tích."
                )

        except Exception as e:
            st.error("Có lỗi xảy ra khi xử lý ảnh.")
            st.exception(e)


# =====================================
# PAGE 3: GUIDE
# =====================================

elif nav == "📚 Cẩm nang":

    st.header("📚 CẨM NANG PHÒNG TRỪ BỆNH LÚA")

    with st.expander("🍂 1. Bệnh đạo ôn (Rice Blast)"):

        st.markdown("""
        **Dấu hiệu nhận biết:**
        - Vết bệnh trên lá thường có hình thoi.
        - Vết bệnh có tâm màu xám, viền nâu.
        - Bệnh nặng có thể làm lá khô và cháy từng vùng.

        **Biện pháp quản lý:**
        - Sử dụng giống lúa có khả năng kháng bệnh phù hợp.
        - Bón phân cân đối, tránh thừa đạm.
        - Thăm đồng thường xuyên để phát hiện sớm.
        - Khi cần sử dụng thuốc, chọn thuốc được phép
          sử dụng và tuân thủ hướng dẫn trên nhãn.
        """)

    with st.expander("🌿 2. Bệnh đốm nâu (Brown Spot)"):

        st.markdown("""
        **Dấu hiệu nhận biết:**
        - Xuất hiện các đốm tròn hoặc bầu dục màu nâu.
        - Vết bệnh có thể xuất hiện trên nhiều vị trí của lá.
        - Bệnh có thể phát triển mạnh khi cây lúa sinh trưởng kém.

        **Biện pháp quản lý:**
        - Sử dụng giống và hạt giống khỏe mạnh.
        - Bón phân cân đối, bổ sung dinh dưỡng phù hợp.
        - Quản lý nước và cải thiện điều kiện canh tác.
        - Theo dõi đồng ruộng và xử lý theo khuyến cáo
          của cơ quan bảo vệ thực vật địa phương.
        """)

    st.info(
        "Kết quả AI chỉ mang tính hỗ trợ nhận diện, "
        "không thay thế chẩn đoán của cán bộ chuyên môn."
    )

# =====================================
# PAGE 5: HISTORY
# =====================================

elif nav == "🕘 Lịch sử":

    st.header("🕘 LỊCH SỬ NHẬN DIỆN")

    if not st.session_state.history:
        st.info("Chưa có lịch sử nhận diện.")
    else:
        for i, item in enumerate(
            reversed(st.session_state.history), start=1
        ):
            st.markdown(f"""
            **Lần {i}**
            - Thời gian: {item['time']}
            - Rice Blast: {item['rice_blast']}
            - Brown Spot: {item['brown_spot']}
            """)
            st.divider()
# =====================================
# PAGE 4: ABOUT
# =====================================

elif nav == "ℹ️ Giới thiệu":

    st.header("ℹ️ GIỚI THIỆU SMART RICE AI")

    st.markdown("""
    **SMART RICE AI** là hệ thống hỗ trợ nhận diện
    bệnh trên lá lúa bằng trí tuệ nhân tạo.

    **Công nghệ sử dụng:**
    - YOLO11: mô hình nhận diện hình ảnh.
    - Streamlit: xây dựng giao diện web.
    - Python: ngôn ngữ lập trình chính.

    **Các lớp bệnh được hỗ trợ:**
    - Rice Blast – Bệnh đạo ôn.
    - Brown Spot – Bệnh đốm nâu.

    **Mục tiêu:**

    Hỗ trợ người dùng tham khảo dấu hiệu bệnh trên lá lúa
    thông qua hình ảnh và kết quả phân tích AI.
    """)

    st.warning(
        "Hệ thống có thể nhận diện sai hoặc bỏ sót vùng bệnh. "
        "Nên kết hợp kiểm tra thực tế và tư vấn chuyên môn."
    )



# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown("""
<div style="
    text-align:center;
    color:#94A3B8;
    padding:20px 15px;
    line-height:1.8;
">
    <b>🌾 SMART RICE AI</b><br>
    YOLO11 | Rice Leaf Disease Detection<br>
    Công cụ hỗ trợ nhận diện bệnh trên lá lúa<br>
    © 2026 SMART RICE AI. All rights reserved.<br>
    Developed by Nguyễn Duy Trường.
</div>
""", unsafe_allow_html=True)
