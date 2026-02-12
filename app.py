# import streamlit as st
# from streamlit_webrtc import webrtc_streamer, WebRtcMode, RTCConfiguration
#
# st.set_page_config(
#     page_title="Hand Gesture Control",
#     layout="wide",
#     initial_sidebar_state="collapsed",
#     menu_items={}
# )
#
# # CSS giữ nguyên + bổ sung cho phần thử nghiệm
# st.markdown("""
# <style>
#     header, .stDeployButton, [data-testid="stWebrtcControls"] { display: none !important; }
#     .stApp { background-color: #0d1117; }
#     .block-container { padding: 1.5rem 3rem !important; max-width: none !important; }
#     section[data-testid="stMainBlockContainer"] { padding: 0 !important; }
#
#     h1, h2, h3, p, div, label, span {
#         color: #58a6ff !important;
#         font-family: 'Segoe UI', system-ui, sans-serif;
#     }
#
#     .status-box {
#         background: #161b22;
#         border: 1px solid #30363d;
#         border-radius: 12px;
#         padding: 1.4rem;
#         margin-bottom: 1.8rem;
#         box-shadow: 0 6px 20px rgba(0,0,0,0.5);
#         height: fit-content !important;
#         align-self: flex-start !important;
#         margin-top: 3rem !important;
#     }
#
#     .green-dot::before { content: "• "; color: #3fb950; font-size: 1.6em; font-weight: bold; }
#     .red-dot::before { content: "• "; color: #d73a49; font-size: 1.6em; font-weight: bold; }
#
#     .element-container:has(iframe[src*="streamlit_webrtc"]) {
#         border: 3px solid #388bfd !important;
#         border-radius: 20px !important;
#         overflow: hidden !important;
#         box-shadow: 0 0 30px rgba(56, 139, 253, 0.5) !important;
#         transition: all 0.4s ease !important;
#         margin-top: 3.5rem !important;
#         margin-bottom: 2.5rem !important;
#         height: 540px !important;
#     }
#
#     .element-container:has(iframe[src*="streamlit_webrtc"]):hover {
#         box-shadow: 0 0 60px rgba(56, 139, 253, 0.9) !important;
#         transform: translateY(-8px) !important;
#         border-color: #58a6ff !important;
#     }
#
#     .element-container:has(iframe[src*="streamlit_webrtc"])::after {
#         content: "";
#         position: absolute;
#         bottom: 0;
#         left: 0;
#         right: 0;
#         height: 140px;
#         background: linear-gradient(to top, rgba(13, 17, 23, 0.95), transparent);
#         pointer-events: none;
#         z-index: 10;
#     }
#
#     .control-row { display: flex; align-items: stretch; gap: 1.2rem; margin: 1.5rem 0; }
#     .stButton > button {
#         background: linear-gradient(90deg, #21262d, #388bfd, #21262d);
#         color: white;
#         border: none;
#         border-radius: 10px;
#         padding: 0.9rem 1.8rem;
#         font-weight: bold;
#         font-size: 1.15rem;
#         height: 56px;
#         width: 100%;
#         transition: all 0.3s ease;
#     }
#     .stButton > button:hover {
#         background: linear-gradient(90deg, #388bfd, #58a6ff, #388bfd);
#         box-shadow: 0 0 30px rgba(88, 166, 255, 0.7);
#         transform: translateY(-4px);
#     }
#
#     .speaker-btn {
#         background: #21262d;
#         color: #58a6ff;
#         border: 1px solid #388bfd;
#         border-radius: 10px;
#         font-size: 1.5rem;
#         height: 56px;
#         width: 64px;
#         transition: all 0.3s ease;
#     }
#     .speaker-btn:hover {
#         background: #388bfd;
#         color: white;
#         box-shadow: 0 0 30px rgba(88, 166, 255, 0.7);
#     }
#
#     .stSlider { margin-bottom: 1.4rem; }
#     .stSlider [data-testid="stTickBar"] { background: linear-gradient(to right, #21262d, #388bfd) !important; }
#     .stSlider [data-testid="stThumb"] { background-color: #58a6ff !important; border: 2px solid #58a6ff; }
#
#     .guide-box {
#         background: #161b22;
#         border: 1px solid #30363d;
#         border-radius: 12px;
#         padding: 1.8rem;
#         margin-top: 2rem;
#         box-shadow: 0 4px 15px rgba(0,0,0,0.4);
#     }
#
#     .test-section {
#         text-align: center;
#         margin-top: 1.5rem;
#     }
#
#     .click-me-wrapper {
#         display: flex;
#         justify-content: center;
#         margin: 1.5rem 0 1rem 0;
#     }
#
#     .colors-row {
#         display: flex;
#         justify-content: center;
#         gap: 1rem;  /* khoảng cách nhỏ giữa các nút */
#         flex-wrap: wrap;
#         margin-bottom: 1rem;
#     }
#
#     .color-btn {
#         padding: 0.8rem 1.6rem;
#         border-radius: 10px;
#         font-size: 1.05rem;
#         font-weight: 600;
#         box-shadow: 0 3px 10px rgba(0,0,0,0.4);
#         transition: transform 0.2s, box-shadow 0.2s;
#         min-width: 200px;
#         text-align: center;
#         color: white !important;
#         border: 1px solid rgba(255,255,255,0.2);
#     }
#     .color-btn:hover {
#         transform: scale(1.05);
#         box-shadow: 0 6px 20px rgba(0,0,0,0.6);
#     }
# </style>
# """, unsafe_allow_html=True)
#
# # Session state
# if 'camera_running' not in st.session_state:
#     st.session_state.camera_running = False
#
# left_col, right_col = st.columns([3, 2])
#
# with left_col:
#     if st.session_state.camera_running:
#         webrtc_streamer(
#             key="live-hand-cam",
#             mode=WebRtcMode.SENDRECV,
#             rtc_configuration=RTCConfiguration(
#                 {"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]}
#             ),
#             media_stream_constraints={"video": True, "audio": False},
#             desired_playing_state=True,
#         )
#
#     st.markdown('<div class="guide-box">', unsafe_allow_html=True)
#     st.markdown("### ℹ️ HƯỚNG DẪN CỬ CHỈ", unsafe_allow_html=True)
#     st.markdown("**Tay phải:** Di chuyển chuột theo lòng bàn tay.")
#     st.markdown("**Tay trái:**")
#     st.markdown("- Chuột trái: Đầu ngón cái chạm đầu ngón trỏ.")
#     st.markdown("- Chuột phải: Đầu ngón cái chạm gốc ngón trỏ.")
#     st.markdown("- Double click: Chạm ngón 2 lần nhanh.")
#     st.markdown('</div>', unsafe_allow_html=True)
#
#     # Phần thử nghiệm
#     st.markdown('<div class="test-section">', unsafe_allow_html=True)
#     st.markdown("**Thử nghiệm:**", unsafe_allow_html=True)
#
#
#     # Nút click me căn giữa, không dính sát trái
#     sp1, center_btn, sp2 = st.columns([1, 2, 1])
#
#     with center_btn:
#         if st.button("click me!", type="primary", use_container_width=True):
#             st.success("Đã click thành công!")
#
#     # 3 nút màu trên cùng 1 dòng, căn giữa, cách nhau nhỏ
#     st.markdown("""
# <div class="colors-row">
# <div class="color-btn" style="background:#a855f7;">
# Chuột trái: Màu tím
# </div>
#
# <div class="color-btn" style="background:#06b6d4;">
# Chuột phải: Màu xanh nước biển
# </div>
#
# <div class="color-btn" style="background:#ef4444;">
# Double click: Màu đỏ
# </div>
# </div>
# """, unsafe_allow_html=True)
#
#
#     st.markdown('</div>', unsafe_allow_html=True)
#
# with right_col:
#     st.markdown('<div class="status-box">', unsafe_allow_html=True)
#     st.markdown("**TRẠNG THÁI**", unsafe_allow_html=True)
#
#     is_active = st.session_state.camera_running
#     detected_hand = "Tay phải" if is_active else None
#
#     if is_active:
#         st.markdown('<p class="green-dot"><strong>Đang hoạt động</strong></p>', unsafe_allow_html=True)
#     else:
#         st.markdown('<p class="red-dot"><strong>Không hoạt động</strong></p>', unsafe_allow_html=True)
#
#     if detected_hand:
#         st.markdown(f'<p style="margin-top: 0.5rem;">• Đã nhận diện {detected_hand}</p>', unsafe_allow_html=True)
#
#     st.markdown('</div>', unsafe_allow_html=True)
#
#     st.markdown("**BẢNG ĐIỀU KHIỂN**", unsafe_allow_html=True)
#
#     st.markdown('<div class="control-row">', unsafe_allow_html=True)
#     start_col, speaker_col = st.columns([5, 1])
#
#     with start_col:
#         btn_label = "Start" if not st.session_state.camera_running else "End"
#         if st.button(f"**{btn_label}**", use_container_width=True, key="start_end_btn"):
#             st.session_state.camera_running = not st.session_state.camera_running
#             st.rerun()
#
#     with speaker_col:
#         if st.button("🔊", key="speaker_btn", help="Bật / Tắt âm thanh"):
#             st.info("Âm thanh đã thay đổi.")
#     st.markdown('</div>', unsafe_allow_html=True)
#
#     st.markdown("### Cài đặt", unsafe_allow_html=True)
#
#     st.slider("Độ nhạy", 0.0, 5.0, 2.5, 0.1)
#     st.slider("Làm mượt", 0.0, 1.0, 0.4, 0.05)
#     st.slider("Ngưỡng chạm", 0.0, 1.0, 0.2, 0.05)
#     st.slider("Ngưỡng click", 0.0, 1.0, 0.35, 0.05)
#     st.slider("Ngưỡng double click", 0.0, 0.5, 0.15, 0.01)
#     st.slider("Độ lớn con chuột", 0.5, 2.0, 1.0, 0.1)
#
#     st.selectbox("Chọn Camera", ["Webcam mặc định", "Camera ngoài"], index=0)
#
