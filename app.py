
from pathlib import Path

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
# CUSTOM CSS - GIAO DIỆN
# =====================================



st.markdown("""
<style>
    /* MAIN BACKGROUND */
    .stApp {
        background: #080D18;
        color: #FFFFFF;
    }

    .main .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* TEXT */
    h1, h2, h3, h4, p, label,
    .stMarkdown, .stCaption {
        color: #FFFFFF;
    }

    [data-testid="stMarkdownContainer"] p {
        color: #E5E7EB;
    }

    /* HEADER */
    .hero {
        background: linear-gradient(120deg, #111827, #14532d, #1d4ed8);
        padding: 38px 32px;
        border-radius: 20px;
        color: #FFFFFF;
        margin-bottom: 28px;
        border: 1px solid #2563EB;
        box-shadow: 0 8px 30px rgba(37, 99, 235, 0.18);
    }

    .hero h1 {
        color: #FFFFFF;
        font-size: 40px;
        font-weight: 800;
    }

    .hero p {
        color: #F3F4F6;
    }

    /* SECTION TITLES */
    .section-title {
        color: #4ADE80;
        font-size: 23px;
        font-weight: 800;
        margin-top: 15px;
    }

    /* DISEASE CARDS */
    .disease-card {
        background: #111827;
        border: 1px solid #334155;
        border-left: 5px solid #22C55E;
        border-radius: 15px;
        padding: 22px;
        min-height: 135px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.25);
    }

    .disease-card h3 {
        color: #4ADE80;
    }

    .disease-card p {
        color: #F9FAFB;
    }

    /* BUTTON */
    div.stButton > button {
        background: linear-gradient(100deg, #15803D, #2563EB);
        color: #FFFFFF !important;
        border: none;
        border-radius: 10px;
        min-height: 48px;
        font-weight: 700;
    }

    div.stButton > button:hover {
        background: linear-gradient(100deg, #166534, #1D4ED8);
        color: #FFFFFF !important;
    }

    /* UPLOADER */
    [data-testid="stFileUploader"] {
        background: #111827;
        border: 1px dashed #3B82F6;
        border-radius: 14px;
        padding: 15px;
        color: #FFFFFF;
    }

    [data-testid="stFileUploader"] * {
        color: #FFFFFF !important;
    }

    /* METRICS */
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
        font-weight: 800;
    }

    /* EXPANDER */
    [data-testid="stExpander"] {
        background: #111827;
        border: 1px solid #334155;
        border-radius: 12px;
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p {
        color: #FFFFFF !important;
    }

    [data-testid="stExpander"] div {
        color: #FFFFFF;
    }

    /* INPUTS */
    input, textarea {
        background: #111827 !important;
        color: #FFFFFF !important;
    }

    /* SLIDER */
    [data-testid="stSlider"] {
        color: #FFFFFF;
    }

    [data-testid="stSlider"] p {
        color: #FFFFFF !important;
    }

    /* ALERTS */
    [data-testid="stAlert"] p {
        color: #FFFFFF !important;
    }

    /* DIVIDER */
    hr {
        border-color: #334155;
    }

    /* FOOTER */
    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)

# =====================================
# NAVIGATION BAR
# =====================================

st.markdown("""
<div style="
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:12px;
    background:#111827;
    border:1px solid #334155;
    padding:16px;
    border-radius:14px;
    margin-bottom:25px;
">
    <a href="#trang-chu" style="color:#4ADE80;text-decoration:none;font-weight:bold;">
        🏠 Trang chủ
    </a>
    <a href="#nhan-dien" style="color:#60A5FA;text-decoration:none;font-weight:bold;">
        🔍 Nhận diện
    </a>
    <a href="#cam-nang" style="color:#4ADE80;text-decoration:none;font-weight:bold;">
        📚 Cẩm nang
    </a>
    <a href="#gioi-thieu" style="color:#60A5FA;text-decoration:none;font-weight:bold;">
        ℹ️ Giới thiệu
    </a>
</div>
""", unsafe_allow_html=True)

# =====================================
# LOAD MODEL
# =====================================

@st.cache_resource
def load_model():
    return YOLO(str(MODEL_PATH))


# =====================================
# HEADER
# =====================================

st.markdown("""
<div class="hero">
    <h1>🌾 SMART RICE AI</h1>
    <p>
        HỆ THỐNG NHẬN DIỆN BỆNH TRÊN LÁ LÚA
        BẰNG TRÍ TUỆ NHÂN TẠO
    </p>
    <p>
        Phát hiện và hỗ trợ nhận biết bệnh đạo ôn,
        bệnh đốm nâu trên lá lúa.
    </p>
</div>
""", unsafe_allow_html=True)

# =====================================
# DISEASE INFORMATION
# =====================================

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
        <p>Hệ thống nhận diện các vùng có dấu hiệu
        bệnh đạo ôn trên lá lúa.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="disease-card">
        <h3>🌿 Brown Spot</h3>
        <p><b>Bệnh đốm nâu</b></p>
        <p>Hệ thống nhận diện các vùng có dấu hiệu
        bệnh đốm nâu trên lá lúa.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# =====================================
# MODEL CHECK
# =====================================

if not MODEL_PATH.exists():
    st.error("Không tìm thấy file best.pt!")
    st.info("Hãy đặt best.pt cùng thư mục với app.py.")
    st.stop()

try:
    with st.spinner("Đang tải mô hình AI..."):
        model = load_model()

    st.success("Mô hình YOLO11 đã sẵn sàng!")

except Exception as e:
    st.error("Không thể tải mô hình AI.")
    st.exception(e)
    st.stop()

# =====================================
# UPLOAD IMAGE
# =====================================

st.markdown(
    '<div class="section-title">📷 Tải ảnh lá lúa</div>',
    unsafe_allow_html=True
)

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

# =====================================
# IMAGE ANALYSIS
# =====================================

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file).convert("RGB")

        st.subheader("Ảnh đầu vào")
        st.image(
            image,
            caption="Ảnh lá lúa ban đầu",
            use_container_width=True
        )

        if st.button("🔍 PHÂN TÍCH ẢNH", type="primary"):

            with st.spinner("AI đang phân tích ảnh..."):

                # GIỮ NGUYÊN CÁCH NHẬN DIỆN ĐÃ KIỂM TRA
                results = model.predict(
                    source=image,
                    conf=confidence,
                    imgsz=640,
                    device="cpu",
                    verbose=False
                )

            result = results[0]

            # =================================
            # ANNOTATED IMAGE
            # =================================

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

            # =================================
            # COUNT DETECTIONS
            # =================================

            counts = {
                "Rice Blast": 0,
                "Brown Spot": 0
            }

            for box in result.boxes:
                class_id = int(box.cls[0])
                class_name = result.names[class_id]

                if class_name in counts:
                    counts[class_name] += 1

            # =================================
            # STATISTICS
            # =================================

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

            # =================================
            # DETECTION DETAILS
            # =================================

            st.divider()
            st.subheader("📋 Chi tiết nhận diện")

            if len(result.boxes) == 0:

                st.warning(
                    "Không phát hiện vùng bệnh nào trong ảnh. "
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

    except Exception as e:

        st.error("Có lỗi xảy ra khi xử lý ảnh.")
        st.exception(e)

else:
    st.info(
        "Hãy tải ảnh lá lúa lên để bắt đầu phân tích."
    )
# =====================================
# HƯỚNG DẪN QUẢN LÝ BỆNH
# =====================================

st.divider()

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
    "Lưu ý: Kết quả AI chỉ mang tính hỗ trợ nhận diện, "
    "không thay thế chẩn đoán của cán bộ chuyên môn."
)
# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown("""
<div style="text-align:center; color:#64806a; padding:15px;">
    <b>🌾 SMART RICE AI</b><br>
    YOLO11 | Rice Leaf Disease Detection<br>
    Công cụ hỗ trợ nhận diện bệnh trên lá lúa
</div>
""", unsafe_allow_html=True)
