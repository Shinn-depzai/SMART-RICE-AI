
from pathlib import Path

import streamlit as st
import numpy as np
from PIL import Image
from ultralytics import YOLO

# ==============================
# CẤU HÌNH WEBSITE
# ==============================

st.set_page_config(
    page_title="SMART RICE AI",
    page_icon="🌾",
    layout="wide"
)

MODEL_PATH = Path(__file__).parent / "best.pt"

# ==============================
# TẢI MODEL YOLO
# ==============================

import hashlib

@st.cache_resource
def load_model():
    model_hash = hashlib.sha256(MODEL_PATH.read_bytes()).hexdigest()
    st.write("MODEL SHA256:", model_hash)
    return YOLO(str(MODEL_PATH))


# ==============================
# GIAO DIỆN
# ==============================

st.title("🌾 SMART RICE AI")
st.subheader("Hệ thống nhận diện bệnh trên lá lúa bằng trí tuệ nhân tạo")

st.markdown("""
SMART RICE AI sử dụng mô hình YOLO11 để nhận diện hai loại bệnh:

- **Rice Blast** – Bệnh đạo ôn
- **Brown Spot** – Bệnh đốm nâu
""")

st.divider()

# ==============================
# KIỂM TRA MODEL
# ==============================

if not MODEL_PATH.exists():
    st.error("Không tìm thấy file best.pt!")
    st.info("Hãy đặt best.pt cùng thư mục với app.py trên GitHub.")
    st.stop()

try:
    with st.spinner("Đang tải mô hình YOLO11..."):
        model = load_model()

    st.success("Mô hình AI đã sẵn sàng!")

except Exception as e:
    st.error("Không thể tải mô hình AI.")
    st.exception(e)
    st.stop()


# ==============================
# TÙY CHỈNH ĐỘ TIN CẬY
# ==============================

confidence = st.slider(
    "Ngưỡng tin cậy (Confidence)",
    min_value=0.1,
    max_value=0.9,
    value=0.25,
    step=0.05
)

# ==============================
# TẢI ẢNH
# ==============================

uploaded_file = st.file_uploader(
    "📷 Chọn ảnh lá lúa cần kiểm tra",
    type=["jpg", "jpeg", "png"]
)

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

                results = model.predict(
                    source=np.array(image),
                    conf=confidence,
                    imgsz=640,
                    device="cpu",
                    verbose=False
                )

            result = results[0]

            # Ảnh đã nhận diện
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

            # Đếm số lượng từng loại bệnh
            counts = {
                "Rice Blast": 0,
                "Brown Spot": 0
            }

            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = result.names[class_id]

                if class_name in counts:
                    counts[class_name] += 1

            # Hiển thị thống kê
            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Tổng số vùng phát hiện",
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

            # Chi tiết từng vùng
            st.divider()
            st.subheader("📋 CHI TIẾT NHẬN DIỆN")

            if len(result.boxes) == 0:

                st.warning(
                    "Không phát hiện vùng bệnh nào trong ảnh."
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

st.divider()

st.caption(
    "SMART RICE AI | YOLO11 | Rice Leaf Disease Detection"
)
