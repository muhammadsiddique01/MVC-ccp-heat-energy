import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="Complex Computing Problem – Heat Energy Analysis",
    layout="wide"
)

# ===============================
# PREMIUM THEME (CSS)
# ===============================
st.markdown("""
<style>

/* Page Background */
.stApp {
    background: radial-gradient(circle at top left, #0f172a, #020617);
    color: #e5e7eb;
}

/* Headings */
h1, h2, h3 {
    font-weight: 700;
    letter-spacing: 0.4px;
}

/* Glass Card */
.glass {
    background: linear-gradient(
        135deg,
        rgba(255,255,255,0.08),
        rgba(255,255,255,0.02)
    );
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-radius: 20px;
    padding: 26px;
    margin-bottom: 28px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 20px 40px rgba(0,0,0,0.5);
}

/* Section Title */
.section-title {
    color: #38bdf8;
    font-size: 20px;
    margin-bottom: 14px;
}

/* Result Card */
.result-box {
    text-align: center;
    padding: 40px;
    border-radius: 22px;
    background: linear-gradient(135deg, #020617, #020617);
    border: 1px solid #22c55e;
    box-shadow: 0 0 40px rgba(34,197,94,0.35);
}

.result-box h1 {
    font-size: 46px;
    color: #22c55e;
    margin: 12px 0;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: #020617;
    font-size: 18px;
    font-weight: 700;
    padding: 14px 30px;
    border-radius: 16px;
    border: none;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-2px) scale(1.03);
    box-shadow: 0 14px 34px rgba(34,197,94,0.45);
}

/* Plot Cards */
.plot-card {
    padding: 18px;
    border-radius: 18px;
    background: linear-gradient(
        135deg,
        rgba(15,23,42,0.9),
        rgba(2,6,23,0.9)
    );
    border: 1px solid rgba(255,255,255,0.06);
}

</style>
""", unsafe_allow_html=True)

# ===============================
# HEADER
# ===============================
st.markdown("""
<h1 style="text-align:center;">Complex Computing Problem – Heat Energy Analysis</h1>
<p style="text-align:center; font-size:18px; color:#9ca3af;">
Triple Integral Evaluation and Visualization
</p>
""", unsafe_allow_html=True)

# ===============================
# MATHEMATICAL PROBLEM
# ===============================
st.markdown('<div class="glass">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Mathematical Problem</div>', unsafe_allow_html=True)

st.markdown("**Triple Integral:**")
st.latex(r"""
\int_{0}^{5}\int_{0}^{4}\int_{0}^{T(x,y)} (50 + 5z)\,dz\,dy\,dx
""")

c1, c2 = st.columns(2)

with c1:
    st.markdown("**Definitions**")
    st.latex(r"T(x,y) = 3 + 0.4x - 0.3y")
    st.latex(r"E(x,y,z) = 50 + 5z")

with c2:
    st.markdown("**Region Constraints**")
    st.latex(r"0 \le x \le 5")
    st.latex(r"0 \le y \le 4")
    st.latex(r"0 \le z \le T(x,y)")

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# COMPUTE BUTTON
# ===============================
compute = st.button("🧮 Compute Total Heat Energy")

# ===============================
# COMPUTATION LOGIC
# ===============================
def T(x, y):
    return 3 + 0.4*x - 0.3*y

dx = dy = 0.1

if compute:
    total_energy = 0.0

    x_vals = np.arange(0, 5 + dx, dx)
    y_vals = np.arange(0, 4 + dy, dy)

    for x in x_vals:
        for y in y_vals:
            t = T(x, y)
            if t > 0:
                total_energy += (50*t + 2.5*t*t) * dx * dy

    # ===============================
    # RESULTS
    # ===============================
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Results</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="result-box">
        <h4>Total Heat Energy Stored</h4>
        <h1>{total_energy:.2f} J</h1>
        <p style="color:#9ca3af;">Calculated using numerical integration</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # ===============================
    # VISUALIZATION
    # ===============================
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Visualization</div>', unsafe_allow_html=True)

    v1, v2 = st.columns(2)

    with v1:
        st.markdown('<div class="plot-card">', unsafe_allow_html=True)
        st.markdown("**Temperature Thickness Surface T(x,y)**")
        X, Y = np.meshgrid(x_vals, y_vals)
        Z = T(X, Y)

        fig = plt.figure()
        ax = fig.add_subplot(111, projection="3d")
        ax.plot_surface(X, Y, Z)
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("T(x,y)")
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with v2:
        st.markdown('<div class="plot-card">', unsafe_allow_html=True)
        st.markdown("**Energy Variation with Depth (z)**")
        z = np.linspace(0, np.max(Z), 100)
        E = 50 + 5*z

        fig2 = plt.figure()
        plt.plot(z, E)
        plt.xlabel("Depth (z)")
        plt.ylabel("Energy Density")
        plt.grid(True)
        st.pyplot(fig2)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # ===============================
    # INTERPRETATION
    # ===============================
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Physical Interpretation</div>', unsafe_allow_html=True)

    st.markdown("""
    Since the energy density function **E(x,y,z) = 50 + 5z** increases
    linearly with depth **z**, the heat energy is not uniformly distributed
    through the metal plate.

    **Conclusion:**  
    Heat energy is more concentrated **deeper inside the material**
    rather than near the surface.
    """)

    st.markdown('</div>', unsafe_allow_html=True)

else:
    st.info("Click **Compute Total Heat Energy** to evaluate the integral and visualize results.")
