
import base64
from collections import Counter
from io import BytesIO

import requests
import streamlit as st
from PIL import Image

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="SMART RICE AI",
    page_icon="🌾",
    layout="wide",
)

st.markdown("""
<style>
.main {
    background-color: #f7faf7;
}
.title {
    text-align: center;
    color: #16834a;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="title">🌾 SMART RICE AI</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="subtitle">'
    'Hệ thống nhận diện bệnh trên lá lúa bằng trí tuệ nhân tạo YOLO11'
    '</div>',
    unsafe_allow_html=True,
)

st.divider()

st.subheader("🔍 Nhận diện bệnh trên lá lúa")

st.write(
    "Tải lên ảnh lá lúa để hệ thống kiểm tra hai loại bệnh "
    "đã được huấn luyện: Rice Blast và Brown Spot."
)

uploaded_file = st.file_uploader(
    "Chọn ảnh lá lúa",
    type=["jpg", "jpeg", "png", "webp"],
)

confidence = st.slider(
    "Ngưỡng độ tin cậy",
    min_value=0.10,
    max_value=0.90,
    value=0.25,
    step=0.05,
)

if uploaded_file is not None:
    image_bytes = uploaded_file.getvalue()

    try:
        original_image = Image.open(
            BytesIO(image_bytes)
        ).convert("RGB")

        left, right = st.columns(2)

        with left:
            st.markdown("**Ảnh gốc**")
            st.image(original_image, use_container_width=True)

        with right:
            st.markdown("**Ảnh nhận diện**")

            if st.button(
                "🌱 BẮT ĐẦU NHẬN DIỆN",
                type="primary",
                use_container_width=True,
            ):
                with st.spinner(
                    "AI đang phân tích ảnh lá lúa..."
                ):
                    try:
                        response = requests.post(
                            API_URL,
                            files={
                                "file": (
                                    uploaded_file.name,
                                    image_bytes,
                                    uploaded_file.type
                                    or "image/jpeg",
                                )
                            },
                            data={
                                "confidence": str(confidence)
                            },
                            timeout=180,
                        )

                        response.raise_for_status()
                        result = response.json()

                        if not result.get("success"):
                            st.error("AI không thể xử lý ảnh.")
                        else:
                            st.session_state["rice_result"] = result

                    except requests.exceptions.ConnectionError:
                        st.error(
                            "Không kết nối được Backend AI. "
                            "Hãy kiểm tra cửa sổ CMD đang chạy Uvicorn."
                        )
                    except requests.exceptions.Timeout:
                        st.error(
                            "AI xử lý quá lâu. Hãy thử lại với ảnh khác."
                        )
                    except requests.exceptions.RequestException as error:
                        st.error(f"Lỗi khi gửi ảnh: {error}")

            result = st.session_state.get("rice_result")

            if result:
                try:
                    annotated_bytes = base64.b64decode(
                        result["annotated_image"]
                    )
                    st.image(
                        annotated_bytes,
                        caption="Ảnh đã được AI đánh dấu",
                        use_container_width=True,
                    )
                except Exception:
                    st.warning("Không đọc được ảnh kết quả.")

    except Exception:
        st.error("File ảnh không hợp lệ.")

result = st.session_state.get("rice_result")

if result:
    st.divider()
    st.subheader("📊 KẾT QUẢ PHÂN TÍCH")

    detections = result.get("detections", [])
    total = result.get("total_detections", 0)

    col1, col2, col3 = st.columns(3)

    col1.metric("Tổng vùng phát hiện", total)

    counts = Counter(
        item["class_name"] for item in detections
    )

    col2.metric(
        "Rice Blast",
        counts.get("Rice Blast", 0),
    )
    col3.metric(
        "Brown Spot",
        counts.get("Brown Spot", 0),
    )

    if total == 0:
        st.info(
            "Không phát hiện vùng bệnh nào vượt ngưỡng "
            "độ tin cậy đã chọn. Điều này không khẳng định "
            "lá lúa hoàn toàn khỏe mạnh."
        )
    else:
        st.markdown("**Chi tiết các vùng được phát hiện**")

        for index, item in enumerate(detections, start=1):
            st.write(
                f"{index}. **{item['class_name']}** — "
                f"Độ tin cậy: {item['confidence_percent']:.2f}%"
            )

    st.caption(
        "Kết quả là dự đoán của mô hình AI, "
        "cần được kiểm tra thêm khi sử dụng thực tế."
    )

st.divider()

st.markdown(
    "<div style='text-align:center;color:#64748b;'>"
    "SMART RICE AI | YOLO11 | Rice Blast & Brown Spot"
    "</div>",
    unsafe_allow_html=True,
)
