# ✨ Vedz AI 

A minimal, fast-to-build astrology-style demo built with *Streamlit*. It collects basic birth details and provides:
A *rule-based reading* (zodiac sign, traits, lucky color/number, simple numerology).
*LLM-generated* (if `OPENAI_API_KEY` is set)
 *Rule-based* fallback (no API required).
A single *Free Q/A* answer that can be about love, career, etc.

How to Use:
*Install al the depedencies*
1) pip install -r requirements.txt

2) streamlit run app.py


  Optional: if  you want LLM answers:-
If you have an OpenAI API key and want AI-generated answers for the free-text question:

Create a .env and put OPENAI_API_KEY="*Your API key Here*"

Then streamlit run app.py

If the key is not set, the app will gracefully fall back to a smart rule-based template.






