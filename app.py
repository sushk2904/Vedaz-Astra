# **Vedaz Astra** — Streamlit app
from dotenv import load_dotenv
import os
from openai import OpenAI 
import streamlit as st
from datetime import date, time, datetime
from dateutil import parser as dateparser

st.set_page_config(page_title="Vedaz Astra", page_icon="✨", layout="centered")

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        color: white;
    }
    .title {
        text-align: center;
        font-size: 32px;
        font-weight: bold;
        color: #ffcc70;
    }
    .card {
        background: rgba(255,255,255,0.08);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 0px 15px rgba(0,0,0,0.4);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>🔮 Vedaz Astra</div>", unsafe_allow_html=True)

load_dotenv()
OPENAI_API_KEY = os.getenv("insert your api key here", "")
client = OpenAI(api_key=OPENAI_API_KEY)
# -----------------
# Session Defaults
# -----------------
if "sign" not in st.session_state:
    st.session_state.sign = None


# ---------- Basic rule data ----------
ZODIAC_RANGES = [
    ("Capricorn", ((12, 22), (1, 19))),  # Dec 22 - Jan 19
    ("Aquarius",  ((1, 20),  (2, 18))),
    ("Pisces",    ((2, 19),  (3, 20))),
    ("Aries",     ((3, 21),  (4, 19))),
    ("Taurus",    ((4, 20),  (5, 20))),
    ("Gemini",    ((5, 21),  (6, 20))),
    ("Cancer",    ((6, 21),  (7, 22))),
    ("Leo",       ((7, 23),  (8, 22))),
    ("Virgo",     ((8, 23),  (9, 22))),
    ("Libra",     ((9, 23),  (10, 22))),
    ("Scorpio",   ((10, 23), (11, 21))),
    ("Sagittarius",((11, 22),(12, 21))),
]

SIGN_META = {
    "Aries": {"element": "Fire", "modality": "Cardinal", "planet": "Mars", "traits": ["Bold", "Energetic", "Decisive"], "lucky_color": "Red", "lucky_number": 9},
    "Taurus": {"element": "Earth", "modality": "Fixed", "planet": "Venus", "traits": ["Patient", "Grounded", "Reliable"], "lucky_color": "Green", "lucky_number": 6},
    "Gemini": {"element": "Air", "modality": "Mutable", "planet": "Mercury", "traits": ["Curious", "Adaptable", "Expressive"], "lucky_color": "Yellow", "lucky_number": 5},
    "Cancer": {"element": "Water", "modality": "Cardinal", "planet": "Moon", "traits": ["Nurturing", "Intuitive", "Protective"], "lucky_color": "Silver", "lucky_number": 2},
    "Leo": {"element": "Fire", "modality": "Fixed", "planet": "Sun", "traits": ["Confident", "Creative", "Warm-hearted"], "lucky_color": "Gold", "lucky_number": 1},
    "Virgo": {"element": "Earth", "modality": "Mutable", "planet": "Mercury", "traits": ["Analytical", "Diligent", "Helpful"], "lucky_color": "Beige", "lucky_number": 5},
    "Libra": {"element": "Air", "modality": "Cardinal", "planet": "Venus", "traits": ["Diplomatic", "Charming", "Balanced"], "lucky_color": "Pink", "lucky_number": 6},
    "Scorpio": {"element": "Water", "modality": "Fixed", "planet": "Pluto/Mars", "traits": ["Intense", "Strategic", "Loyal"], "lucky_color": "Maroon", "lucky_number": 8},
    "Sagittarius": {"element": "Fire", "modality": "Mutable", "planet": "Jupiter", "traits": ["Adventurous", "Optimistic", "Honest"], "lucky_color": "Purple", "lucky_number": 3},
    "Capricorn": {"element": "Earth", "modality": "Cardinal", "planet": "Saturn", "traits": ["Ambitious", "Disciplined", "Pragmatic"], "lucky_color": "Black", "lucky_number": 8},
    "Aquarius": {"element": "Air", "modality": "Fixed", "planet": "Uranus/Saturn", "traits": ["Original", "Visionary", "Humanitarian"], "lucky_color": "Electric Blue", "lucky_number": 4},
    "Pisces": {"element": "Water", "modality": "Mutable", "planet": "Neptune/Jupiter", "traits": ["Empathic", "Imaginative", "Gentle"], "lucky_color": "Sea Green", "lucky_number": 7},
}

CATEGORY_TEMPLATES = {
    "career": {
        "Aries": "Your drive and quick decision-making open doors. Focus on roles that reward initiative. A mid-year shift could bring recognition.",
        "Taurus": "Steady progress beats sudden leaps. Long-term projects and finance-related roles favor you this cycle.",
        "Gemini": "Communication is your edge. Networking and upskilling lead to new collaborations and offers.",
        "Cancer": "Team leadership through empathy stands out. Consider roles that blend people-care with strategy.",
        "Leo": "Visibility increases. Showcase your work confidently; a mentor may accelerate your growth.",
        "Virgo": "Systems thinking helps you automate and scale. Precision delivers measurable wins.",
        "Libra": "Partnerships bring opportunity. Negotiate fairly; balance ambition with relationships.",
        "Scorpio": "Deep work yields breakthroughs. Research and strategy roles feel aligned and rewarding.",
        "Sagittarius": "Exploration pays off—pitches, travel, or international teams expand your horizons.",
        "Capricorn": "Consistency compounds. Expect tangible outcomes in Q3 if you stick to your plan.",
        "Aquarius": "Innovation attracts attention. Pitch original ideas and use communities to test them.",
        "Pisces": "Creative intuition guides you. Roles with storytelling or design-thinking suit you now."
    },
    "love": {
        "Aries": "Directness sparks connection. Shared adventures deepen bonds.",
        "Taurus": "Stability and small rituals nurture romance. Slow and steady wins hearts.",
        "Gemini": "Playful conversation lights the way. Stay curious and open.",
        "Cancer": "Emotional safety is key. Home-centered moments strengthen ties.",
        "Leo": "Warmth and generosity attract. Express appreciation loudly.",
        "Virgo": "Thoughtful acts matter. Clarity heals misunderstandings.",
        "Libra": "Harmony grows through honest dialogue and shared beauty.",
        "Scorpio": "Depth over breadth. Vulnerability brings transformative closeness.",
        "Sagittarius": "Give space for growth. Adventures together align values.",
        "Capricorn": "Commitment talks mature. Build long-term plans calmly.",
        "Aquarius": "Unconventional dates and ideas bond you strongly.",
        "Pisces": "Gentleness and artful gestures speak volumes."
    },
    "health": {
        "Aries": "Channel energy into consistent routines. Mindful rest prevents burnout.",
        "Taurus": "Ground through nature and nutrition. Slow, sustainable habits stick.",
        "Gemini": "Alternate workouts to avoid boredom. Breathwork helps focus.",
        "Cancer": "Hydration and sleep rhythms stabilize your mood and stamina.",
        "Leo": "Heart-centered exercises and creative outlets boost vitality.",
        "Virgo": "Track metrics lightly. Small optimizations bring big gains.",
        "Libra": "Balance social time with solo care. Flexibility practices help.",
        "Scorpio": "Transform stress with strength training and reflection.",
        "Sagittarius": "Outdoor movement and mobility work support performance.",
        "Capricorn": "Structure your plan; consistency brings resilience.",
        "Aquarius": "Try community-based fitness or novel sports to stay engaged.",
        "Pisces": "Gentle flows and water-based activities restore energy."
    }
}

DISCLAIMER = "This is an demonstration app combining astrology, numerology, and AI."

# ---------- Utility functions ----------
def zodiac_for(month: int, day: int) -> str:
    for sign, ((start_m, start_d), (end_m, end_d)) in ZODIAC_RANGES:
        start = (start_m, start_d)
        end = (end_m, end_d)
        if start_m <= end_m:
            if (month, day) >= start and (month, day) <= end:
                return sign
        else:
            # wraps year end (Capricorn)
            if (month, day) >= start or (month, day) <= end:
                return sign
    return "Unknown"

def life_path_number(d: date) -> int:
    # Simple numerology: sum digits until single digit (1-9)
    s = sum(int(ch) for ch in d.strftime("%Y%m%d"))
    while s > 9 and s not in (11, 22, 33):
        s = sum(int(ch) for ch in str(s))
    return s

def make_core_reading(name, dob: date, tob: time, place: str):
    sign = zodiac_for(dob.month, dob.day)
    meta = SIGN_META.get(sign, {})
    lp = life_path_number(dob)
    traits = ", ".join(meta.get("traits", []))
    txt = (
        f"Hi {name}, based on your birth date you fall under **{sign}**.\n\n"
        f"- Element: **{meta.get('element','—')}** | Modality: **{meta.get('modality','—')}** | Ruling planet: **{meta.get('planet','—')}**\n"
        f"- Signature traits: **{traits or '—'}**\n"
        f"- Lucky color: **{meta.get('lucky_color','—')}** | Lucky number: **{meta.get('lucky_number','—')}**\n"
        f"- Life Path Number (numerology): **{lp}**\n\n"
        f"Birth time and place noted: **{tob.strftime('%H:%M')}**, **{place}**. "
        f"Use this as a gentle guide, not a rulebook."
    )
    return sign, lp, txt

def categorize_question(q: str) -> str:
    ql = q.lower()
    if any(k in ql for k in ["job", "career", "internship", "promotion", "work", "startup", "money", "finance", "study", "exam"]):
        return "career"
    if any(k in ql for k in ["love", "relationship", "marriage", "partner", "crush", "romance"]):
        return "love"
    if any(k in ql for k in ["health", "fitness", "diet", "sleep", "stress", "anxiety"]):
        return "health"
    return "career"

def llm_answer(sign: str, question: str) -> str:
    """
    Use OpenAI if API key present; otherwise use rule template.
    """
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            sys_prompt = (
                "You are an astrology-style assistant. Use gentle, uplifting language. "
                "Ground guidance in the user's zodiac sign without making deterministic claims. "
                "Keep answers to 4–6 sentences."
            )
            user_msg = f"Sign: {sign}\nQuestion: {question}\nProvide helpful, non-deterministic guidance."
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": user_msg},
                ],
                temperature=0.8,
                max_tokens=220,
            )
            return resp.choices[0].message.content.strip()
        except Exception as e:
            return f"(LLM unavailable, using rule-based response)\n\n{rule_based_answer(sign, question)}"
    else:
        return rule_based_answer(sign, question)

def rule_based_answer(sign: str, question: str) -> str:
    cat = categorize_question(question)
    base = CATEGORY_TEMPLATES.get(cat, {}).get(sign, "Trust your rhythm; small, steady steps align you with opportunity.")
    add = {
        "career": " Clarify your priorities for the next 12 weeks and act on one measurable step each week.",
        "love": " Honest conversations and small gestures create momentum—notice what feels mutually supportive.",
        "health": " Keep it sustainable—consistency over intensity. Track how you feel, not just numbers.",
    }[cat]
    return f"{base}{add}"

# ---------- UI ----------
st.set_page_config(page_title="Vedaz Astra", page_icon="✨", layout="centered")

st.title("AI Astrologer✨")
st.caption("An educational demo combining zodiac, numerology, and LLMs (chat gpt-4o-mini)")

with st.form("birth_form"):
    name = st.text_input("Name", value="")
    col1, col2 = st.columns(2)
    with col1:
        dob = st.date_input("Date of Birth", value=date(2000, 1, 1))
    with col2:
        tob = st.time_input("Time of Birth", value=time(12, 0))
    place = st.text_input("Place of Birth (City, Country)", value="")
    submitted = st.form_submit_button("Get Reading")
    if submitted:
        if not name or not place:
            st.warning("Please fill in your **Name** and **Place of Birth** to continue.")
        else:
            sign, lp, reading = make_core_reading(name, dob, tob, place)
            st.session_state.sign = sign #I was facing this issue where sign was not defined in the one free question section but now its fixed as the zodiac sign was not getting stored in session state, so I added this line
            st.success(f"Sign detected: {sign}")
            st.markdown(reading)

            st.divider()
st.subheader("Ask a question")

with st.form("question_form"):
    q = st.text_area(
        "Type one question (career, love, health, etc.)",
        placeholder="e.g., Will I get Vedz Intership after sumbitting this project?"
    )
    q_submitted = st.form_submit_button("Get Answer")

if q_submitted:
    if not q.strip():
        st.info("Please enter a question.")
    elif not st.session_state.sign:
        st.warning("Please fill your birth details first to generate your zodiac sign.")
    else:
        answer = llm_answer(st.session_state.sign, q)
        st.markdown(f"**Your Question:** {q}")
        st.markdown(f"**Response:** {answer}")


st.caption(DISCLAIMER)

st.markdown("---")
st.markdown("**How it works**: We calculate your zodiac sign from your birth date, combine it with basic sign metadata and a simple numerology life-path calculation, and optionally use an LLM (if your `OPENAI_API_KEY` is set) to draft an astrology-style answer to your question.")

