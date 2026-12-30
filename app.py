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
            st.caption(
                "Simulateur de moteur physique en temps réel (Calculs vectoriels et cinématiques)."
            )
        with head_right:
            b1, b2, b3 = st.columns(3)
            b1.button("Lune", on_click=set_preset, args=(1.62,), use_container_width=True)
            b2.button("Mars", on_click=set_preset, args=(3.72,), use_container_width=True)
            b3.button(
                "Reset",
                on_click=set_preset,
                args=(9.81, 50.0, 45.0),
                use_container_width=True,
            )

        c1, c2, c3 = st.columns(3)
        with c1:
            v0 = st.slider(
                "Vitesse Initiale (m/s)",
                min_value=5.0,
                max_value=150.0,
                step=1.0,
                key="v0",
            )
        with c2:
            angle = st.slider(
                "Angle de Tir (Degrés)",
                min_value=1.0,
                max_value=89.0,
                step=1.0,
                key="angle",
            )
        with c3:
            gravity = st.slider(
                "Gravité (m/s²)",
                min_value=1.0,
                max_value=25.0,
                step=0.01,
                key="gravity",
            )

        vx, vy, flight_time, max_height, range_m = compute_ballistics(
            v0, angle, gravity
        )

        k1, k2, k3 = st.columns(3)
        k1.metric("Portée Maximale", f"{range_m:.2f} m")
        k2.metric("Hauteur Atteinte", f"{max_height:.2f} m")
        k3.metric("Temps de Vol", f"{flight_time:.2f} s")

        nb_points = 100
        safe_time = max(flight_time, 0.01)
        points = []
        for i in range(nb_points + 1):
            t_i = (safe_time * i) / nb_points
            x_i = vx * t_i
            y_i = max(0.0, vy * t_i - 0.5 * gravity * (t_i**2))
            points.append({"X (m)": x_i, "Y (m)": y_i})

        st.line_chart(points, x="X (m)", y="Y (m)", color="#38bdf8")

with social_col:
    with st.container(border=True):
        st.subheader("Panneau social")
        st.caption("Groupe : Session Studio")
        st.divider()
        st.markdown("**Emala!** (Développeur Principal)")
        st.markdown("**Membres du Studio :**")
        st.markdown("**Alex_Dev**  \n:green[Édition de shaders]")
        st.markdown("**NvidiaEng**  \n:green[Optimisation CUDA]")
        st.write("")
        if st.button("Ouvrir le Chat Studio", use_container_width=True):
            st.session_state.chat_open = not st.session_state.chat_open

        if st.session_state.chat_open:
            st.info("Chat Studio connecté à **Session Studio**.")
