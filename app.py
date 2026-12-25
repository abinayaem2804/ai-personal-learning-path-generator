import streamlit as st
from datetime import date, timedelta

import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="Learning Path Generator", page_icon="🧭")

st.markdown(
    "<h1 style='text-align: center;'>🧭 AI Personal Learning Path Generator</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align: center; color: gray; font-size: 18px;'>Tell us your goal and level. Get a path made just for you.</p>",
    unsafe_allow_html=True
)
st.divider()
goal = st.text_input("What do you want to learn or become?", placeholder="Example: Python developer")

level = st.selectbox(
    "What is your current level?",
    ["Complete beginner", "Know the basics", "Intermediate"]
)

hours = st.slider("How many hours can you study per day?", 1, 6, 2)

if st.button("Create my path"):
    if goal.strip() == "":
        st.warning("Please enter your goal first.")
    else:
        prompt = f"""Create a personal learning path for this learner.
Goal: {goal}
Current level: {level}
Study time: {hours} hours per day

Return ONLY valid JSON in exactly this format:
{{"title": "path title", "steps": [{{"step": 1, "name": "step name", "topics": ["topic 1", "topic 2"], "days": 5, "project": "one small project idea for this step"}}]}}
Rules:
- Use 5 to 7 steps, starting from the learner's current level.
- Give 3 to 4 topics per step.
- "days" is the number of days needed, based on the study time per day.
- Do not invent facts.
"""
        with st.spinner("Creating your path..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config={"response_mime_type": "application/json"}
            )
            data = json.loads(response.text)
        if isinstance(data, list):
            data = data[0]
        st.session_state["path"] = data

if "path" in st.session_state:
    path = st.session_state["path"]
    st.subheader(path["title"])
    total_days = sum(s["days"] for s in path["steps"])
    finish_date = date.today() + timedelta(days=total_days)
    st.info(f"📅 Total {total_days} days. If you start today, you will finish by {finish_date.strftime('%d %b %Y')}!")
    total = sum(len(s["topics"]) for s in path["steps"])
    done = sum(
        1 for s in path["steps"] for t in s["topics"]
        if st.session_state.get(f"s{s['step']}_{t}", False)
    )
    st.progress(done / total)
    st.write(f"Progress: {done} / {total} topics completed")

    for step in path["steps"]:
        st.markdown(
            f"""
            <div style="background-color:#1e3a5f; padding:15px; border-radius:10px; margin-bottom:10px;">
                <h4 style="color:white; margin:0;">Step {step['step']}: {step['name']}</h4>
                <p style="color:#9ec5fe; margin:5px 0 0 0;">📅 {step['days']} days</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    for topic in step["topics"]:
            st.checkbox(topic, key=f"s{step['step']}_{topic}")
    st.success(f"🛠️ Mini project: {step.get('project', 'Not available')}")
    text = path["title"] + "\n\n"
    for s in path["steps"]:
        text += f"Step {s['step']}: {s['name']} ({s['days']} days)\n"
        for t in s["topics"]:
            text += f"  - {t}\n"
        text += f"  Mini project: {s.get('project', 'N/A')}\n\n"

    st.download_button("📥 Download my path", text, file_name="my_learning_path.txt")