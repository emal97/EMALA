import math
import streamlit as st

st.set_page_config(
    page_title="Emala Engine v4.1 - Laboratoire de Physique",
    layout="wide",
)

defaults = {
    "v0": 50.0,
    "angle": 45.0,
    "gravity": 9.81,
    "chat_open": False,
    "active_tab": "Moteur Studio",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


def set_preset(
    gravity_val: float,
    v0_val: float | None = None,
    angle_val: float | None = None,
):
    st.session_state.gravity = gravity_val
    if v0_val is not None:
        st.session_state.v0 = v0_val
    if angle_val is not None:
        st.session_state.angle = angle_val


def compute_ballistics(v0: float, angle_deg: float, gravity: float):
    rad = math.radians(angle_deg)
    vx = v0 * math.cos(rad)
    vy = v0 * math.sin(rad)
    flight_time = (2.0 * vy) / gravity
    max_height = (vy**2) / (2.0 * gravity)
    range_m = vx * flight_time
    return vx, vy, flight_time, max_height, range_m



nav_items = ["Boutique", "Bibliothèque", "Moteur Studio", "Communauté"]
nav_cols = st.columns([1, 1, 1.2, 1, 2.2])

for i, label in enumerate(nav_items):
    with nav_cols[i]:
        btn_type = "primary" if st.session_state.active_tab == label else "secondary"
        if st.button(label, type=btn_type, use_container_width=True):
            st.session_state.active_tab = label
            st.rerun()

with nav_cols[4]:
    st.caption("Emala Engine v4.1 · Studio Pro Actif")

st.divider()

main_col, social_col = st.columns([3.2, 1.1], gap="large")

with main_col:
    if st.session_state.active_tab != "Moteur Studio":
        st.title(st.session_state.active_tab)
        st.info(f"Section **{st.session_state.active_tab}** en cours de préparation.")
    else:
        head_left, head_right = st.columns([2.2, 1.2])
        with head_left:
            st.title("Laboratoire de Physique & Trajectoire 3D")
