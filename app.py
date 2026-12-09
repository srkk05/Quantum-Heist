
import secrets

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
        radial-gradient(ellipse at 10% 0%, rgba(56,189,248,0.10), transparent 35%),
        radial-gradient(ellipse at 90% 20%, rgba(167,139,250,0.09), transparent 35%),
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
    font-size: 0.70rem;
    letter-spacing: 3px;
    color: var(--electric);
    font-weight: 600;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(3rem, 8vw, 6.2rem);
    line-height: 1.08;
    font-weight: 900;
    letter-spacing: -3px;
    background: linear-gradient(100deg, #FFFFFF 15%, #38BDF8 55%, #A78BFA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 18px 0;
}

.hero-subtitle {
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 4px;
    color: #94A3B8;
    font-size: 0.78rem;
}

.section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 1rem;
    letter-spacing: 2px;
    color: #F8FAFC;
    margin: 12px 0;
}

.panel {
    background: linear-gradient(145deg, rgba(20,35,63,0.88), rgba(10,17,33,0.95));
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 16px;
    box-shadow: 0 8px 35px rgba(0,0,0,0.20);
}

.panel-label {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.67rem;
    letter-spacing: 2px;
    color: var(--electric);
    margin-bottom: 12px;
}

.metric-card {
    background: linear-gradient(145deg, rgba(20,35,63,0.90), rgba(10,17,33,0.95));
    border: 1px solid rgba(56,189,248,0.22);
    border-radius: 12px;
    padding: 17px 18px;
    min-height: 105px;
}

.metric-value {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.65rem;
    font-weight: 800;
    color: #FFFFFF;
    margin-top: 8px;
}

.metric-caption {
    font-size: 0.68rem;
    letter-spacing: 1.5px;
    color: #94A3B8;
}

.code-chip {
    background: rgba(56,189,248,0.07);
    border: 1px solid rgba(56,189,248,0.25);
    border-radius: 8px;
    padding: 17px 5px;
    text-align: center;
    margin-bottom: 12px;
}

.code-number {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
    letter-spacing: 3px;
    color: #CBD5E1;
}

.code-status {
    font-size: 0.60rem;
    letter-spacing: 2px;
    color: #64748B;
    margin-top: 7px;
}

.status-online {
    color: #4ADE80;
    font-size: 0.76rem;
    letter-spacing: 1px;
    font-weight: 700;
}

.status-danger {
    color: #F87171;
    font-size: 0.76rem;
    letter-spacing: 1px;
    font-weight: 700;
}

.status-waiting {
    color: #FBBF24;
    font-size: 0.76rem;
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
    font-size: 0.75rem;
    letter-spacing: 3px;
}

.small-muted {
    color: #94A3B8;
    font-size: 0.83rem;
    line-height: 1.8;
}

.stButton > button {
    width: 100%;
    min-height: 48px;
    border-radius: 8px;
    border: 1px solid #38BDF8;
    background: linear-gradient(100deg, #0369A1, #2563EB);
    color: white;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 1.3px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #A78BFA;
    background: linear-gradient(100deg, #0284C7, #7C3AED);
    box-shadow: 0 0 20px rgba(56,189,248,0.25);
    color: white;
}

.stButton > button:disabled {
    opacity: 0.4;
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

div[data-testid="stExpander"] {
    border: 1px solid rgba(56,189,248,0.20);
    border-radius: 10px;
    background: rgba(20,35,63,0.35);
}

@media(max-width: 700px) {
    .hero-title {
        letter-spacing: -1px;
    }

    .hero-subtitle {
        letter-spacing: 2px;
        font-size: 0.65rem;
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
    """Create a phase oracle that marks the target state."""

    if len(target) != 3 or any(bit not in "01" for bit in target):
        raise ValueError("Target must be a valid 3-bit binary string.")

    qc = QuantumCircuit(3, name="Oracle")

    # Qiskit displays measured strings as c2 c1 c0.
    # Therefore target[2] maps to qubit 0.
    for qubit in range(3):
        if target[2 - qubit] == "0":
            qc.x(qubit)

    # Multi-controlled Z operation.
    qc.h(2)
    qc.ccx(0, 1, 2)
    qc.h(2)

    # Undo the X transformations.
    for qubit in range(3):
        if target[2 - qubit] == "0":
            qc.x(qubit)

    return qc


def create_diffuser():
    """Grover diffusion operator."""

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
    """Construct and execute Grover's search circuit."""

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

def show_header():

    st.markdown("""
    <div style="display:flex;justify-content:space-between;
    align-items:center;flex-wrap:wrap;gap:10px;">

        <div class="eyebrow">◈ QUANTUM HEIST</div>

        <div class="status-online">● SYSTEM ONLINE</div>

    </div>

    <div class="neon-divider"></div>
    """, unsafe_allow_html=True)


def show_metric(label, value):

    st.markdown(f"""
    <div class="metric-card">

        <div class="metric-caption">{label}</div>

        <div class="metric-value">{value}</div>

    </div>
    """, unsafe_allow_html=True)


def section_heading(number, heading):

    st.markdown(f"""
    <div class="section-title">
        {number} / {heading}
    </div>
    """, unsafe_allow_html=True)


def create_probability_chart(probabilities):

    codes = list(probabilities.keys())
    values = [probabilities[code] * 100 for code in codes]

    highest = max(values)

    # Highlight the most frequently measured outcome.
    colors = [
        "#38BDF8" if value == highest else "#263D60"
        for value in values
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=codes,
            y=values,
            marker=dict(
                color=colors,
                line=dict(
                    color=[
                        "#A78BFA" if value == highest
                        else "rgba(56,189,248,0.20)"
                        for value in values
                    ],
                    width=1.5
                )
            ),
            text=[f"{value:.1f}%" for value in values],
            textposition="outside",
            textfont=dict(
                family="Inter",
                size=12,
                color="#F8FAFC"
            ),
            hovertemplate=(
                "<b>Access code: %{x}</b><br>"
                "Measured probability: %{y:.2f}%"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        title=dict(
            text="MEASUREMENT PROBABILITY DISTRIBUTION",
            x=0.02,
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
            title=dict(
                text="POSSIBLE ACCESS CODES",
                font=dict(size=11, color="#94A3B8")
            ),
            tickfont=dict(size=12, color="#CBD5E1"),
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            title=dict(
                text="PROBABILITY (%)",
                font=dict(size=11, color="#94A3B8")
            ),
            range=[0, max(20, highest * 1.25)],
            gridcolor="rgba(148,163,184,0.12)",
            zeroline=False,
            ticksuffix="%"
        ),
        showlegend=False,
        height=390,
        bargap=0.42,
        margin=dict(l=20, r=25, t=75, b=55),
        hoverlabel=dict(
            bgcolor="#14233F",
            bordercolor="#38BDF8",
            font=dict(color="#F8FAFC")
        )
    )

    return fig


# ============================================================
# HOME SCREEN
# ============================================================

def show_home():

    show_header()

    st.markdown("""
    <div style="text-align:center;padding:65px 0 35px;">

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
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel" style="max-width:650px;margin:0 auto 22px;
    text-align:center;">

        <div class="panel-label">MISSION OVERVIEW</div>

        <div style="font-family:Orbitron;color:#F8FAFC;
        font-size:1.05rem;margin-bottom:12px;">
            THE VAULT IS WAITING
        </div>

        <div class="small-muted">
            A hidden access code is protected inside a digital vault.
            Configure a quantum search operation, study the results,
            and attempt to identify the correct code.
        </div>

    </div>
    """, unsafe_allow_html=True)

    _, center, _ = st.columns([1, 1.2, 1])

    with center:
        if st.button("INITIATE HEIST  →"):
            st.session_state.page = "briefing"
            st.rerun()

    st.markdown("""
    <div style="text-align:center;margin-top:55px;"
         class="small-muted">
        POWERED BY QISKIT // GROVER'S SEARCH ALGORITHM
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# MISSION BRIEFING
# ============================================================

def show_briefing():

    show_header()

    st.markdown("""
    <div class="eyebrow">OPERATIVE 001 / MISSION FILE</div>

    <h1 style="font-family:Orbitron;">
        THE VAULT
    </h1>

    <div class="mission-number">
        MISSION 01 / PHASE 01
    </div>

    <div class="neon-divider"></div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel">

        <div class="panel-label">MISSION BRIEFING</div>

        <div style="font-family:Orbitron;color:#F8FAFC;
        font-size:1rem;margin-bottom:12px;">
            YOUR OBJECTIVE
        </div>

        <div class="small-muted">
            A highly secured digital vault contains a hidden
            three-bit access code.

            Your mission is to identify the correct code using a
            quantum search operation powered by Grover's algorithm.

            Configure your attack, analyse the measurement results,
            and identify the correct access code before the vault locks.
        </div>

    </div>
    """, unsafe_allow_html=True)

    section_heading("01", "ENCRYPTED ACCESS SPACE")

    cols = st.columns(4)

    for i in range(8):

        with cols[i % 4]:

            st.markdown(f"""
            <div class="code-chip">

                <div class="code-number">
                    {format(i, "03b")}
                </div>

                <div class="code-status">
                    UNKNOWN
                </div>

            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric("QUANTUM REGISTER", "3 QUBITS")

    with col2:
        show_metric("POSSIBLE CODES", "08")

    with col3:
        show_metric("AVAILABLE ATTEMPTS", "03")

    st.markdown("<div style='height:15px'></div>",
                unsafe_allow_html=True)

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
            "Your quantum search identified the correct code. "
            "Grover's algorithm amplified the target state's "
            "probability, making it significantly more likely "
            "to appear during measurement."
        )

        st.session_state.message = "ACCESS GRANTED"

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

        else:

            st.session_state.message = (
                f"ACCESS DENIED. {remaining} attempt(s) remaining."
            )


# ============================================================
# MISSION DEBRIEF
# ============================================================

def show_debrief():

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    section_heading("05", "MISSION DEBRIEF")

    if st.session_state.success:

        st.markdown("""
        <div class="panel"
             style="border-color:rgba(74,222,128,0.5);">

            <div style="color:#4ADE80;
            font-family:Orbitron;font-size:1.8rem;
            font-weight:800;">
                ACCESS GRANTED
            </div>

            <div class="small-muted">
                VAULT SUCCESSFULLY CRACKED
            </div>

        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="panel"
             style="border-color:rgba(248,113,113,0.5);">

            <div style="color:#F87171;
            font-family:Orbitron;font-size:1.8rem;
            font-weight:800;">
                VAULT LOCKED
            </div>

            <div class="small-muted">
                ALL ACCESS ATTEMPTS EXHAUSTED
            </div>

        </div>
        """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        show_metric("XP EARNED", st.session_state.xp)

    with c2:
        show_metric("ATTEMPTS USED", st.session_state.attempts_used)

    with c3:
        show_metric("GROVER ITERATIONS",
                    st.session_state.iterations_used)

    st.markdown(f"""
    <div class="panel">

        <div class="panel-label">TRUE ACCESS CODE</div>

        <div class="metric-value">
            {st.session_state.target}
        </div>

        <p class="small-muted">
            The hidden code is revealed because the mission has ended.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel">

        <div class="panel-label">QUANTUM ANALYSIS</div>

        <div style="color:#F8FAFC;font-weight:700;
        margin-bottom:10px;">
            WHAT HAPPENED DURING THE ATTACK?
        </div>

        <div class="small-muted">
            • Hadamard gates created an equal superposition.<br>
            • The oracle marked the hidden code through a phase flip.<br>
            • The diffuser amplified the target amplitude.<br>
            • Measurement produced a probability distribution.
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.write(st.session_state.debrief)

    if st.button("RESTART MISSION  ↻"):
        initialize_game()
        st.rerun()


# ============================================================
# SECURITY TERMINAL
# ============================================================

def show_terminal():

    show_header()

    st.markdown("""
    <div class="eyebrow">
        OPERATIVE 001 / LEVEL 01
    </div>

    <h1 style="font-family:Orbitron;">
        SECURITY TERMINAL
    </h1>

    <div class="mission-number">
        MISSION 01 / PHASE 02
    </div>

    <div class="neon-divider"></div>
    """, unsafe_allow_html=True)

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

    st.markdown('<div class="neon-divider"></div>',
                unsafe_allow_html=True)

    # --------------------------------------------------------
    # Attack configuration
    # --------------------------------------------------------

    section_heading("01", "QUANTUM ATTACK CONFIGURATION")

    left, right = st.columns(2)

    with left:

        st.markdown("""
        <div class="panel-label">QUANTUM ITERATIONS</div>
        """, unsafe_allow_html=True)

        iterations = st.selectbox(
            "Select Grover iterations",
            options=[0, 1, 2],
            index=1,
            key="iteration_selector",
            disabled=st.session_state.completed
        )

        st.markdown("""
        <div class="small-muted">
            Controls the number of amplitude amplification
            operations performed by Grover's algorithm.
        </div>
        """, unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class="panel-label">MEASUREMENT SHOTS</div>
        """, unsafe_allow_html=True)

        shots = st.selectbox(
            "Select measurement shots",
            options=[512, 1024, 2048, 4096],
            index=2,
            key="shots_selector",
            disabled=st.session_state.completed
        )

        st.markdown("""
        <div class="small-muted">
            Determines how many times the circuit is executed
            to estimate the probability distribution.
        </div>
        """, unsafe_allow_html=True)

    if st.button(
        "EXECUTE QUANTUM ATTACK  →",
        disabled=st.session_state.completed
    ):

        execute_attack(iterations, shots)
        st.rerun()

    # --------------------------------------------------------
    # Attack results
    # --------------------------------------------------------

    if st.session_state.attack_executed:

        st.markdown('<div class="neon-divider"></div>',
                    unsafe_allow_html=True)

        st.markdown("""
        <div class="status-online">
            ● QUANTUM ATTACK EXECUTED
        </div>

        <div class="small-muted">
            Backend: Qiskit Aer simulator on classical hardware.
        </div>
        """, unsafe_allow_html=True)

        if st.session_state.message == "ACCESS DENIED":
            st.warning(st.session_state.message)

        # ----------------------------------------------------
        # Probability chart
        # ----------------------------------------------------

        section_heading("02", "MEASUREMENT ANALYSIS")

        fig = create_probability_chart(
            st.session_state.probabilities
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        # ----------------------------------------------------
        # Measurement summary
        # ----------------------------------------------------

        most_likely = max(
            st.session_state.probabilities,
            key=st.session_state.probabilities.get
        )

        highest_probability = (
            st.session_state.probabilities[most_likely] * 100
        )

        a, b = st.columns(2)

        with a:
            show_metric("MOST MEASURED OUTCOME", most_likely)

        with b:
            show_metric("HIGHEST MEASURED PROBABILITY",
                        f"{highest_probability:.2f}%")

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

        section_heading("03", "QUANTUM CIRCUIT")

        st.markdown("""
        <div class="small-muted">
            This circuit represents the quantum operations used
            to perform Grover's search.
        </div>
        """, unsafe_allow_html=True)

        st.code(
            str(st.session_state.circuit.draw(output="text")),
            language="text"
        )

        # ----------------------------------------------------
        # Guessing terminal
        # ----------------------------------------------------

        st.markdown('<div class="neon-divider"></div>',
                    unsafe_allow_html=True)

        section_heading("04", "ENCRYPTED ACCESS TERMINAL")

        st.markdown("""
        <div class="small-muted">
            Analyse the probability distribution and submit
            your suspected three-bit access code.
        </div>
        """, unsafe_allow_html=True)

        if not st.session_state.completed:

            guess = st.text_input(
                "ENTER ACCESS CODE",
                max_chars=3,
                placeholder="000",
                key="guess_input"
            )

            if st.button("SUBMIT ACCESS CODE"):

                submit_code(guess)
                st.rerun()

        else:

            show_debrief()

    else:

        st.markdown("""
        <div class="panel">

            <div class="panel-label">ATTACK STATUS</div>

            <div class="status-waiting">
                ● AWAITING QUANTUM EXECUTION
            </div>

            <p class="small-muted">
                Configure your attack and initialize the
                quantum search engine to begin analysis.
            </p>

        </div>
        """, unsafe_allow_html=True)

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
