
import math
import random
import secrets

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


# ============================================================
# QUANTUM HEIST
# A QUANTUM CYBERSECURITY EXPERIENCE
# ============================================================

st.set_page_config(
    page_title="QUANTUM HEIST | Mission 01",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800;900&family=Inter:wght@300;400;500;600;700;800&display=swap');

:root {
    --obsidian: #080D1A;
    --midnight: #14233F;
    --electric: #38BDF8;
    --violet: #A78BFA;
    --white: #F8FAFC;
    --muted: #94A3B8;
    --border: rgba(56,189,248,0.20);
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(56,189,248,0.09), transparent 35%),
        radial-gradient(ellipse at 90% 20%, rgba(167,139,250,0.08), transparent 35%),
        #080D1A;
    color: var(--white);
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: var(--white) !important;
}

p, label {
    color: #CBD5E1;
}

.eyebrow {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.72rem;
    letter-spacing: 3px;
    color: var(--electric);
    font-weight: 600;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(2.7rem, 7vw, 5.7rem);
    line-height: 1.08;
    font-weight: 900;
    letter-spacing: -3px;
    background: linear-gradient(100deg, #FFFFFF 15%, #38BDF8 55%, #A78BFA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 15px 0;
}

.hero-subtitle {
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 4px;
    color: #94A3B8;
    font-size: 0.82rem;
}

.section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.15rem;
    letter-spacing: 2px;
    color: #F8FAFC;
    margin-bottom: 12px;
}

.panel {
    background: linear-gradient(145deg, rgba(20,35,63,0.88), rgba(10,17,33,0.95));
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 23px;
    margin-bottom: 16px;
    box-shadow: 0 8px 35px rgba(0,0,0,0.20);
}

.panel-label {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.68rem;
    letter-spacing: 2px;
    color: var(--electric);
    margin-bottom: 10px;
}

.metric-value {
    font-family: 'Orbitron', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #FFFFFF;
}

.metric-caption {
    font-size: 0.75rem;
    letter-spacing: 1px;
    color: #94A3B8;
}

.code-chip {
    display: inline-block;
    font-family: 'Orbitron', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    letter-spacing: 3px;
    padding: 12px 17px;
    margin: 5px;
    border: 1px solid rgba(56,189,248,0.25);
    border-radius: 8px;
    background: rgba(56,189,248,0.07);
    color: #CBD5E1;
}

.status-online {
    color: #4ADE80;
    font-size: 0.78rem;
    letter-spacing: 1px;
    font-weight: 700;
}

.status-danger {
    color: #F87171;
    font-size: 0.78rem;
    letter-spacing: 1px;
    font-weight: 700;
}

.neon-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #38BDF8, #A78BFA, transparent);
    margin: 25px 0;
}

.mission-number {
    font-family: 'Orbitron', sans-serif;
    color: #38BDF8;
    font-size: 0.8rem;
    letter-spacing: 3px;
}

.small-muted {
    color: #94A3B8;
    font-size: 0.85rem;
    line-height: 1.7;
}

.stButton > button {
    width: 100%;
    min-height: 48px;
    border-radius: 8px;
    border: 1px solid #38BDF8;
    background: linear-gradient(100deg, #0369A1, #2563EB);
    color: white;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #A78BFA;
    background: linear-gradient(100deg, #0284C7, #7C3AED);
    box-shadow: 0 0 20px rgba(56,189,248,0.25);
    color: white;
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"] > div {
    background: #101B30 !important;
    color: white !important;
    border-color: rgba(56,189,248,0.35) !important;
}

.stSlider [data-baseweb="slider"] {
    color: #38BDF8;
}

div[data-testid="stAlert"] {
    background: rgba(20,35,63,0.9);
    border: 1px solid var(--border);
}

.stCodeBlock {
    border: 1px solid rgba(56,189,248,0.2);
    border-radius: 10px;
}

div[data-testid="stMetric"] {
    background: rgba(20,35,63,0.65);
    border: 1px solid rgba(56,189,248,0.18);
    padding: 15px;
    border-radius: 10px;
}

@media(max-width: 700px) {
    .hero-title {
        letter-spacing: -1px;
    }

    .panel {
        padding: 16px;
    }
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# QUANTUM ENGINE
# ============================================================

SIMULATOR = AerSimulator()


def create_oracle(target):
    """
    Create a phase oracle that marks the target bitstring.

    The target state receives a phase flip:
        |target> -> -|target>
    """

    if len(target) != 3 or any(bit not in "01" for bit in target):
        raise ValueError("Target must be a valid 3-bit binary string.")

    qc = QuantumCircuit(3, name="Oracle")

    # Qiskit displays measured strings as c2 c1 c0.
    # Therefore, target[2] maps to qubit 0.
    for qubit in range(3):
        if target[2 - qubit] == "0":
            qc.x(qubit)

    # Multi-controlled Z gate.
    qc.h(2)
    qc.ccx(0, 1, 2)
    qc.h(2)

    # Undo the X transformations.
    for qubit in range(3):
        if target[2 - qubit] == "0":
            qc.x(qubit)

    return qc


def create_diffuser():
    """
    Grover diffusion operator.

    Amplifies the probability amplitude of the marked state.
    """

    qc = QuantumCircuit(3, name="Diffuser")

    qc.h([0, 1, 2])
    qc.x([0, 1, 2])

    qc.h(2)
    qc.ccx(0, 1, 2)
    qc.h(2)

    qc.x([0, 1, 2])
    qc.h([0, 1, 2])

    return qc


def run_grover(target, shots=2048, iterations=1):
    """
    Construct and execute Grover's search circuit.

    Returns:
        circuit
        measurement counts
    """

    if iterations not in [0, 1, 2]:
        raise ValueError("Iterations must be 0, 1 or 2.")

    if shots not in [512, 1024, 2048, 4096]:
        raise ValueError("Unsupported shot count.")

    qc = QuantumCircuit(3, 3)

    # Step 1: Equal superposition.
    qc.h([0, 1, 2])
    qc.barrier()

    oracle = create_oracle(target)
    diffuser = create_diffuser()

    # Step 2: Grover iterations.
    for _ in range(iterations):
        qc.compose(oracle, inplace=True)
        qc.barrier()

        qc.compose(diffuser, inplace=True)
        qc.barrier()

    # Step 3: Measurement.
    qc.measure([0, 1, 2], [0, 1, 2])

    compiled = transpile(qc, SIMULATOR)
    result = SIMULATOR.run(
        compiled,
        shots=shots
    ).result()

    counts = result.get_counts()

    return qc, counts


def calculate_probabilities(counts, shots):
    """Return probabilities for all eight possible codes."""

    probabilities = {}

    for number in range(8):
        code = format(number, "03b")
        probabilities[code] = counts.get(code, 0) / shots

    return probabilities


# ============================================================
# GAME STATE
# ============================================================

def initialize_game():
    st.session_state.target = secrets.choice(
        [format(i, "03b") for i in range(8)]
    )

    st.session_state.attempts_used = 0
    st.session_state.max_attempts = 3

    st.session_state.xp = 0
    st.session_state.completed = False
    st.session_state.success = False

    st.session_state.attack_executed = False
    st.session_state.attacks_used = 0

    st.session_state.counts = None
    st.session_state.probabilities = None
    st.session_state.circuit = None

    st.session_state.iterations_used = 0
    st.session_state.shots_used = 0

    st.session_state.page = "home"
    st.session_state.message = ""
    st.session_state.debrief = ""


if "page" not in st.session_state:
    initialize_game()


# ============================================================
# DISPLAY HELPERS
# ============================================================

def panel_start(label):
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">{label}</div>
        """,
        unsafe_allow_html=True
    )


def panel_end():
    st.markdown("</div>", unsafe_allow_html=True)


def show_header():
    st.markdown(
        """
        <div style="display:flex;justify-content:space-between;
        align-items:center;flex-wrap:wrap;gap:10px;">
            <div class="eyebrow">◈ QUANTUM HEIST</div>
            <div class="status-online">● SYSTEM ONLINE</div>
        </div>
        <div class="neon-divider"></div>
        """,
        unsafe_allow_html=True
    )


def show_metric(label, value):
    st.markdown(
        f"""
        <div class="panel">
            <div class="metric-caption">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def create_probability_chart(probabilities):
    codes = list(probabilities.keys())
    values = [probabilities[code] * 100 for code in codes]

    colors = [
        "#38BDF8" if value == max(values) else "#263D60"
        for value in values
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=codes,
            y=values,
            marker_color=colors,
            text=[f"{value:.2f}%" for value in values],
            textposition="outside",
            hovertemplate=(
                "Access code: %{x}<br>"
                "Probability: %{y:.2f}%<extra></extra>"
            )
        )
    )

    fig.update_layout(
        title=dict(
            text="MEASUREMENT PROBABILITY DISTRIBUTION",
            font=dict(
                family="Orbitron",
                size=14,
                color="#F8FAFC"
            )
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#CBD5E1"
        ),
        xaxis=dict(
            title="POSSIBLE ACCESS CODES",
            gridcolor="rgba(148,163,184,0.10)"
        ),
        yaxis=dict(
            title="PROBABILITY (%)",
            range=[0, 110],
            gridcolor="rgba(148,163,184,0.12)"
        ),
        showlegend=False,
        height=390,
        margin=dict(l=20, r=20, t=70, b=40)
    )

    return fig


# ============================================================
# HOME SCREEN
# ============================================================

def show_home():

    show_header()

    st.markdown(
        """
        <div style="text-align:center;padding:65px 0 45px;">
            <div class="eyebrow">
                CLASSIFIED OPERATION // OPERATIVE 001
            </div>

            <div class="hero-title">
                QUANTUM<br>HEIST
            </div>

            <div class="hero-subtitle">
                A QUANTUM CYBERSECURITY EXPERIENCE
            </div>

            <div class="neon-divider"
                 style="max-width:450px;margin:30px auto;">
            </div>

            <p class="small-muted">
                One vault. Eight possible codes.<br>
                One quantum algorithm.
            </p>

            <div class="mission-number" style="margin-top:25px;">
                MISSION 01 / THE VAULT
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    _, center, _ = st.columns([1, 1.2, 1])

    with center:
        if st.button("INITIATE HEIST  →"):
            st.session_state.page = "briefing"
            st.rerun()

    st.markdown(
        """
        <div style="text-align:center;margin-top:65px;"
             class="small-muted">
            POWERED BY QISKIT // GROVER'S SEARCH ALGORITHM
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# MISSION BRIEFING
# ============================================================

def show_briefing():

    show_header()

    st.markdown(
        """
        <div class="eyebrow">OPERATIVE 001 / MISSION FILE</div>
        <h1 style="font-family:Orbitron;">
            THE VAULT
        </h1>
        <div class="mission-number">
            MISSION 01 / PHASE 01
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)

    panel_start("MISSION BRIEFING")

    st.markdown("""
    ### Your objective

    A highly secured digital vault contains a hidden three-bit
    access code.

    Your mission is to identify the correct code using a
    quantum search attack powered by **Grover's algorithm**.

    You have access to a quantum simulation terminal.

    Configure your attack, analyse the measurement results,
    and identify the correct access code before the vault locks.
    """)

    panel_end()

    st.markdown('<div class="section-title">ENCRYPTED ACCESS SPACE</div>',
                unsafe_allow_html=True)

    cols = st.columns(4)

    for i in range(8):
        with cols[i % 4]:
            st.markdown(
                f"""
                <div style="
                    background:rgba(20,35,63,0.8);
                    border:1px solid rgba(56,189,248,0.2);
                    border-radius:8px;
                    padding:18px 5px;
                    text-align:center;
                    margin-bottom:12px;
                ">
                    <div style="
                        font-family:Orbitron;
                        font-size:1.2rem;
                        letter-spacing:3px;
                        color:#CBD5E1;
                    ">{format(i, "03b")}</div>
                    <div style="
                        font-size:0.65rem;
                        color:#64748B;
                        margin-top:7px;
                        letter-spacing:2px;
                    ">UNKNOWN</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric("QUANTUM REGISTER", "3 QUBITS")

    with col2:
        show_metric("POSSIBLE CODES", "08")

    with col3:
        show_metric("AVAILABLE ATTEMPTS", "03")

    if st.button("ENTER SECURITY TERMINAL  →"):
        st.session_state.page = "terminal"
        st.rerun()

    if st.button("← RETURN TO MAIN MENU"):
        st.session_state.page = "home"
        st.rerun()


# ============================================================
# QUANTUM ATTACK
# ============================================================

def execute_attack(iterations, shots):

    if st.session_state.completed:
        st.warning("Mission already completed. Restart to play again.")
        return

    try:
        with st.spinner("INITIALIZING QUANTUM CIRCUIT..."):

            circuit, counts = run_grover(
                target=st.session_state.target,
                shots=shots,
                iterations=iterations
            )

            probabilities = calculate_probabilities(
                counts,
                shots
            )

        st.session_state.circuit = circuit
        st.session_state.counts = counts
        st.session_state.probabilities = probabilities

        st.session_state.iterations_used = iterations
        st.session_state.shots_used = shots

        st.session_state.attack_executed = True
        st.session_state.attacks_used += 1

        st.session_state.message = (
            "QUANTUM ATTACK EXECUTED SUCCESSFULLY"
        )

        st.success(
            "Quantum attack complete. Measurement data received."
        )

    except Exception as error:
        st.error(f"Quantum simulation failed: {error}")


# ============================================================
# GUESS VALIDATION AND XP
# ============================================================

def submit_code(guess):

    if st.session_state.completed:
        return

    if not st.session_state.attack_executed:
        st.warning("Execute a quantum attack before submitting a code.")
        return

    guess = guess.strip()

    if len(guess) != 3 or any(bit not in "01" for bit in guess):
        st.warning("Enter a valid three-bit binary code.")
        return

    st.session_state.attempts_used += 1

    if guess == st.session_state.target:

        unused_attempts = (
            st.session_state.max_attempts
            - st.session_state.attempts_used
        )

        iteration_bonus = (
            100 * st.session_state.iterations_used
        )

        earned_xp = (
            500
            + iteration_bonus
            + (50 * unused_attempts)
        )

        st.session_state.xp = earned_xp
        st.session_state.completed = True
        st.session_state.success = True

        st.session_state.debrief = (
            "The vault was successfully accessed. "
            "Your quantum attack identified the correct code. "
            "Grover's algorithm amplified the target state's "
            "probability, making it significantly more likely "
            "to appear during measurement."
        )

        st.session_state.message = "ACCESS GRANTED"

        st.rerun()

    else:

        remaining = (
            st.session_state.max_attempts
            - st.session_state.attempts_used
        )

        if remaining <= 0:

            st.session_state.completed = True
            st.session_state.success = False

            st.session_state.debrief = (
                "The vault has locked after three incorrect "
                "access attempts. Review the probability "
                "distribution and understand how Grover's "
                "algorithm amplifies the marked state."
            )

            st.session_state.message = "VAULT LOCKED"

            st.rerun()

        else:
            st.session_state.message = "ACCESS DENIED"

            st.warning(
                f"Incorrect code. {remaining} attempt(s) remaining."
            )


# ============================================================
# MISSION DEBRIEF
# ============================================================

def show_debrief():

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    st.markdown(
        """
        <div class="eyebrow">MISSION REPORT / CLASSIFIED</div>
        <div class="section-title">MISSION DEBRIEF</div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.success:

        st.markdown(
            """
            <div class="panel"
                 style="border-color:rgba(74,222,128,0.5);">
                <div style="
                    color:#4ADE80;
                    font-family:Orbitron;
                    font-size:1.7rem;
                    font-weight:800;
                ">
                    ACCESS GRANTED
                </div>
                <div class="small-muted">
                    VAULT SUCCESSFULLY CRACKED
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <div class="panel"
                 style="border-color:rgba(248,113,113,0.5);">
                <div style="
                    color:#F87171;
                    font-family:Orbitron;
                    font-size:1.7rem;
                    font-weight:800;
                ">
                    VAULT LOCKED
                </div>
                <div class="small-muted">
                    ALL ACCESS ATTEMPTS EXHAUSTED
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    c1, c2, c3 = st.columns(3)

    with c1:
        show_metric("XP EARNED", st.session_state.xp)

    with c2:
        show_metric(
            "ATTEMPTS USED",
            st.session_state.attempts_used
        )

    with c3:
        show_metric(
            "GROVER ITERATIONS",
            st.session_state.iterations_used
        )

    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">TRUE ACCESS CODE</div>
            <div class="metric-value">
                {st.session_state.target}
            </div>
            <p class="small-muted">
                The hidden code is revealed because the mission
                has ended.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    panel_start("QUANTUM ANALYSIS")

    st.write(st.session_state.debrief)

    st.markdown("""
    **What happened during the attack?**

    - Hadamard gates created an equal superposition.
    - The oracle marked the hidden code through a phase flip.
    - The diffuser amplified the target amplitude.
    - Measurement produced a probability distribution.
    """)

    panel_end()

    if st.button("RESTART MISSION  ↻"):
        initialize_game()
        st.rerun()


# ============================================================
# SECURITY TERMINAL
# ============================================================

def show_terminal():

    show_header()

    st.markdown(
        """
        <div class="eyebrow">
            OPERATIVE 001 / LEVEL 01
        </div>
        <h1 style="font-family:Orbitron;">
            SECURITY TERMINAL
        </h1>
        <div class="mission-number">
            MISSION 01 / PHASE 02
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    # --------------------------------------------------------
    # Top metrics
    # --------------------------------------------------------

    remaining = (
        st.session_state.max_attempts
        - st.session_state.attempts_used
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        show_metric("QUANTUM REGISTER", "3 QUBITS")

    with c2:
        show_metric("ATTEMPTS REMAINING", remaining)

    with c3:
        show_metric("PLAYER XP", st.session_state.xp)

    # --------------------------------------------------------
    # Quantum attack controls
    # --------------------------------------------------------

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">01 / QUANTUM ATTACK CONFIGURATION</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1, 1])

    with left:

        panel_start("QUANTUM ITERATIONS")

        iterations = st.selectbox(
            "Select Grover iterations",
            options=[0, 1, 2],
            index=1,
            key="iteration_selector"
        )

        st.markdown("""
        <div class="small-muted">
            Iterations control the number of amplitude
            amplification operations.
        </div>
        """)

        panel_end()

    with right:

        panel_start("MEASUREMENT SHOTS")

        shots = st.selectbox(
            "Select measurement shots",
            options=[512, 1024, 2048, 4096],
            index=2,
            key="shots_selector"
        )

        st.markdown("""
        <div class="small-muted">
            Shots determine how many times the circuit
            is executed to estimate the probability distribution.
        </div>
        """)

        panel_end()

    if st.button("EXECUTE QUANTUM ATTACK  →",
                 disabled=st.session_state.completed):

        execute_attack(iterations, shots)
        st.rerun()

    if st.session_state.attack_executed:

        st.markdown(
            """
            <div class="status-online">
                ● QUANTUM ATTACK EXECUTED
            </div>
            <div class="small-muted">
                Backend: Qiskit Aer simulator on classical hardware.
            </div>
            """,
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # Probability chart
        # ----------------------------------------------------

        st.markdown('<div class="neon-divider"></div>',
                    unsafe_allow_html=True)

        st.markdown(
            '<div class="section-title">02 / MEASUREMENT ANALYSIS</div>',
            unsafe_allow_html=True
        )

        fig = create_probability_chart(
            st.session_state.probabilities
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        # ----------------------------------------------------
        # Measurement counts
        # ----------------------------------------------------

        with st.expander("VIEW RAW MEASUREMENT COUNTS"):

            st.json(
                dict(
                    sorted(
                        st.session_state.counts.items()
                    )
                )
            )

        # ----------------------------------------------------
        # Quantum circuit
        # ----------------------------------------------------

        st.markdown('<div class="neon-divider"></div>',
                    unsafe_allow_html=True)

        st.markdown(
            '<div class="section-title">03 / QUANTUM CIRCUIT</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="small-muted">
                The following circuit represents the operations
                used to perform Grover's quantum search.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.code(
            str(st.session_state.circuit.draw(output="text")),
            language="text"
        )

        # ----------------------------------------------------
        # Guessing terminal
        # ----------------------------------------------------

        st.markdown('<div class="neon-divider"></div>',
                    unsafe_allow_html=True)

        st.markdown(
            '<div class="section-title">04 / ENCRYPTED ACCESS TERMINAL</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="small-muted">
                Analyse the probability distribution and submit
                your suspected three-bit access code.
            </div>
            """,
            unsafe_allow_html=True
        )

        if not st.session_state.completed:

            guess = st.text_input(
                "ENTER ACCESS CODE",
                max_chars=3,
                placeholder="000",
                key="guess_input"
            )

            if st.button("SUBMIT ACCESS CODE"):

                submit_code(guess)

                if not st.session_state.completed:
                    st.rerun()

        else:
            show_debrief()

    else:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-label">ATTACK STATUS</div>
                <div class="metric-value"
                     style="font-size:1.2rem;color:#FBBF24;">
                    AWAITING QUANTUM EXECUTION
                </div>
                <p class="small-muted">
                    Configure your attack and initialize the
                    quantum search engine to begin analysis.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("← RETURN TO MISSION BRIEFING"):
        st.session_state.page = "briefing"
        st.rerun()


# ============================================================
# APPLICATION ROUTER
# ============================================================

if st.session_state.page == "home":
    show_home()

elif st.session_state.page == "briefing":
    show_briefing()

elif st.session_state.page == "terminal":
    show_terminal()
