import streamlit as st
import math

# Page configuration
st.set_page_config(
    page_title="Scientific Calculator",
    page_icon="🧮",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern UI
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Calculator container */
    .calculator-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 25px;
        padding: 30px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
    }
    
    /* Display screen */
    .display {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        font-size: 28px;
        font-family: 'Courier New', monospace;
        text-align: right;
        margin-bottom: 20px;
        min-height: 80px;
        box-shadow: inset 0 4px 10px rgba(0, 0, 0, 0.3);
        word-wrap: break-word;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        height: 60px;
        font-size: 18px;
        font-weight: 600;
        border-radius: 12px;
        border: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
    }
    
    /* History section */
    .history-item {
        background: #f8f9fa;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
        border-left: 4px solid #667eea;
    }
    
    /* Title styling */
    h1 {
        color: white;
        text-align: center;
        font-size: 3em;
        margin-bottom: 10px;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    .subtitle {
        color: rgba(255, 255, 255, 0.9);
        text-align: center;
        font-size: 1.2em;
        margin-bottom: 30px;
    }
    
    /* Input field styling */
    .stTextInput > div > div > input {
        font-size: 20px;
        font-family: 'Courier New', monospace;
        padding: 15px;
        border-radius: 10px;
        border: 2px solid #667eea;
    }
    
    /* Error and success messages */
    .stAlert {
        border-radius: 10px;
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "input" not in st.session_state:
    st.session_state["input"] = ""
if "history" not in st.session_state:
    st.session_state["history"] = []
if "error" not in st.session_state:
    st.session_state["error"] = None
if "memory" not in st.session_state:
    st.session_state["memory"] = 0

# Helper functions
def _build_allowed_names():
    allowed = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
    allowed.update({"abs": abs, "round": round, "pow": pow, "sum": sum, "max": max, "min": min})
    return allowed

ALLOWED_NAMES = _build_allowed_names()

def safe_eval(expr: str):
    """Safely evaluate a mathematical expression"""
    expr = expr.replace("^", "**").replace("÷", "/").replace("×", "*")
    code = compile(expr, "<string>", "eval")
    for name in code.co_names:
        if name not in ALLOWED_NAMES:
            raise NameError(f"'{name}' is not allowed")
    return eval(code, {"__builtins__": {}}, ALLOWED_NAMES)

def fmt_result(value):
    if isinstance(value, float):
        if abs(value) < 1e-10:
            return "0"
        return f"{value:.12g}"
    return str(value)

def append_char(c: str):
    st.session_state["input"] += c
    st.session_state["error"] = None

def backspace():
    st.session_state["input"] = st.session_state["input"][:-1]
    st.session_state["error"] = None

def clear():
    st.session_state["input"] = ""
    st.session_state["error"] = None

def clear_all():
    st.session_state["input"] = ""
    st.session_state["error"] = None
    st.session_state["history"] = []

def do_eval():
    expr = st.session_state.get("input", "").strip()
    if not expr:
        st.session_state["error"] = "Empty expression"
        return
    try:
        result = safe_eval(expr)
        st.session_state["error"] = None
        formatted_result = fmt_result(result)
        st.session_state["history"].append({"expr": expr, "result": formatted_result})
        st.session_state["input"] = formatted_result
    except ZeroDivisionError:
        st.session_state["error"] = "⚠️ Division by zero"
    except Exception as e:
        st.session_state["error"] = f"⚠️ Error: {str(e)}"

def memory_add():
    try:
        if st.session_state["input"]:
            val = safe_eval(st.session_state["input"])
            st.session_state["memory"] += val
    except:
        pass

def memory_recall():
    st.session_state["input"] = str(st.session_state["memory"])

def memory_clear():
    st.session_state["memory"] = 0

# Header
st.markdown("# 🧮 Scientific Calculator")
st.markdown("<p class='subtitle'>Advanced mathematical calculations made easy</p>", unsafe_allow_html=True)

# Display container
st.markdown("<div class='calculator-container'>", unsafe_allow_html=True)

# Display screen
current_display = st.session_state.get("input", "0") or "0"
st.markdown(f"<div class='display'>{current_display}</div>", unsafe_allow_html=True)

# Error or status display
if st.session_state.get("error"):
    st.error(st.session_state["error"])

# Memory indicator
if st.session_state["memory"] != 0:
    st.info(f"📝 Memory: {st.session_state['memory']}")

# Input field for keyboard entry
st.text_input("Type expression here:", key="input_field", placeholder="e.g., sin(pi/2) + log(100)", 
              on_change=lambda: st.session_state.update({"input": st.session_state.input_field}),
              label_visibility="collapsed")

st.markdown("---")

# Memory and Clear buttons
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    if st.button("MC", help="Memory Clear"):
        memory_clear()
with col2:
    if st.button("MR", help="Memory Recall"):
        memory_recall()
with col3:
    if st.button("M+", help="Memory Add"):
        memory_add()
with col4:
    if st.button("AC", help="All Clear"):
        clear_all()
with col5:
    if st.button("C", help="Clear"):
        clear()

st.markdown("### Scientific Functions")

# Scientific function buttons
sci_rows = [
    [("sin(", "sin"), ("cos(", "cos"), ("tan(", "tan"), ("π", "pi")],
    [("asin(", "asin"), ("acos(", "acos"), ("atan(", "atan"), ("e", "e")],
    [("log(", "ln"), ("log10(", "log₁₀"), ("sqrt(", "√"), ("factorial(", "n!")],
    [("pow(", "xʸ"), ("abs(", "|x|"), ("ceil(", "⌈x⌉"), ("floor(", "⌊x⌋")],
]

for row in sci_rows:
    cols = st.columns(4)
    for (value, label), col in zip(row, cols):
        with col:
            if st.button(label, key=f"sci_{label}"):
                append_char(value)

st.markdown("---")
st.markdown("### Standard Calculator")

# Number and operator buttons
button_rows = [
    [("(", "("), (")", ")"), ("**", "xⁿ"), ("⌫", "←")],
    [("7", "7"), ("8", "8"), ("9", "9"), ("/", "÷")],
    [("4", "4"), ("5", "5"), ("6", "6"), ("*", "×")],
    [("1", "1"), ("2", "2"), ("3", "3"), ("-", "−")],
    [("0", "0"), (".", "."), ("=", "="), ("+", "+")],
]

for row in button_rows:
    cols = st.columns(4)
    for (value, label), col in zip(row, cols):
        with col:
            if value == "⌫":
                if st.button(label, key=f"btn_{label}"):
                    backspace()
            elif value == "=":
                if st.button(label, key=f"btn_{label}", type="primary"):
                    do_eval()
            else:
                if st.button(label, key=f"btn_{label}"):
                    append_char(value)

st.markdown("</div>", unsafe_allow_html=True)

# History section
st.markdown("---")
st.markdown("### 📜 Calculation History")

hist = list(reversed(st.session_state.get("history", [])))
if hist:
    for i, item in enumerate(hist[:10]):
        st.markdown(f"<div class='history-item'><b>{item['expr']}</b> = {item['result']}</div>", 
                   unsafe_allow_html=True)
else:
    st.info("No calculations yet. Start calculating!")

# Footer with examples
st.markdown("---")
with st.expander("💡 Usage Examples & Tips"):
    st.markdown("""
    **Trigonometric Functions:**
    - `sin(pi/2)` → 1.0
    - `cos(0)` → 1.0
    - `tan(pi/4)` → 1.0
    
    **Logarithms:**
    - `log(e)` → 1.0 (natural log)
    - `log10(100)` → 2.0 (base 10)
    
    **Power & Roots:**
    - `2**8` or `pow(2, 8)` → 256
    - `sqrt(16)` → 4.0
    
    **Other Functions:**
    - `factorial(5)` → 120
    - `abs(-10)` → 10
    - `ceil(4.3)` → 5
    - `floor(4.8)` → 4
    
    **Constants:**
    - `pi` → 3.14159...
    - `e` → 2.71828...
    
    **Tips:**
    - Use keyboard for faster input
    - Press Enter to calculate
    - Chain calculations by using previous result
    - Use M+ to add to memory, MR to recall
    """)

