import streamlit as st

st.set_page_config(layout="wide")

# -------------WELCOME----------------
with st.container(border=True):
    st.subheader("WELCOME TO STRIDE!")
    st.markdown(
        "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
        "Less CHAOS. More CLOCKED-IN."
        "</h4>",
        unsafe_allow_html=True
    )
    st.write(
        "Your all-in-one space to organise your studies, stay focused, track your progress and turn your goals into achievements.")
    st.divider()
    a1, a2, a3 = st.columns(3)
    with a1:
        st.write("PLAN SMARTER")
    with a2:
        st.write("FOCUS BETTER")
    with a3:
        st.write("ACHIEVE MORE")

st.write("")
st.write("")
st.write("")

# -----------WHAT AND WHY STRIDE---------------
b1, b2 = st.columns(2)
with b1:
    with st.container(border=True, height=230):
        st.markdown(
            "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
            "What is STRIDE?"
            "</h4>",
            unsafe_allow_html=True
        )
        st.write(
            "STRIDE is an all-in-one student productivity platform designed to make academic life more organised, focused and rewarding. It brings together essential study tools, from managing daily tasks and tracking productivity to creating personalised exam timetables and keeping track of chapters. With STRIDE, you can plan your day, manage your exam preparation, stay focused and monitor your progress — all in one place.")
with b2:
    with st.container(border=True, height=230):
        st.markdown(
            "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
            "Why STRIDE?"
            "</h4>",
            unsafe_allow_html=True
        )
        st.write(
            "Managing academics involves more than just studying. Balancing assignments, deadlines, exam preparation and daily goals can sometimes become overwhelming. STRIDE aims to simplify this journey by bringing everything together in one platform. It helps you: Stay organised and manage your time effectively. Build consistent study and focus habits. Plan exam preparation with personalised timetables. Keep track of chapters and academic progress. Stay motivated through XP, levels and achievements. Because productivity isn't about doing everything at once — it's about making consistent progress, one step at a time.")

st.write("")
st.write("")
st.write("")

# ---------------FEATURES-----------------

st.markdown("""
<style>
.feature-card {
    border: 1px solid rgba(128,128,128,0.3);
    border-radius: 14px;
    padding: 20px;
    min-height: 100px;
    transition: all 0.3s ease;
    margin-bottom: 15px;
}

.feature-card:hover {
    border-color: #8B9CFF;
    box-shadow: 0 5px 18px rgba(100,100,255,0.15);
    background-color: rgba(139,156,255,0.06);
}

.feature-title {
    font-size: 19px;
    font-weight: 600;
}

.feature-content {
    max-height: 0;
    opacity: 0;
    overflow: hidden;
    margin-top: 0;
    transition: max-height 0.7s ease-in-out,
                opacity 0.7s ease-in-out,
                margin-top 1s ease-in-out;
}

.feature-card:hover .feature-content {
    max-height: 400px;
    opacity: 1;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)


def feature_card(title, description, points):
    items = "".join(f"<li>{point}</li>" for point in points)

    html = f"""
    <div class="feature-card">
        <div class="feature-title">{title}</div>
        <div class="feature-content">
            <p>{description}</p>
            <ul>{items}</ul>
        </div>
    </div>
    """

    st.markdown(html, unsafe_allow_html=True)


c1, c2 = st.columns(2)

with c1:
    feature_card(
        "📝 Daily Planner • To-do list",
        "Organise your day by managing tasks, setting priorities and keeping track of deadlines.",
        [
            "Add, manage and categorise daily tasks.",
            "Set task priorities and due dates.",
            "Track completed tasks."
        ]
    )

with c2:
    feature_card(
        "📊 Progress Tracker • Focus Sessions",
        "Monitor your productivity, build consistency and understand your progress.",
        [
            "Track your total XP and current level.",
            "Monitor your daily productivity streak.",
            "Keep track of focus sessions.",
            "Earn badges and celebrate achievements."
        ]
    )

c3, c4 = st.columns(2)

with c3:
    feature_card(
        "🎓 Exam Portal • Personalised Timetable",
        "Make exam preparation easier with a personalised study timetable.",
        [
            "Create personalised study timetables.",
            "Organise your exam preparation.",
            "Allocate study time to subjects.",
            "Plan your preparation systematically."
        ]
    )

with c4:
    feature_card(
        "📚 Chapter List • Subject-wise Organisation",
        "Keep your syllabus organised with subject-wise chapter lists.",
        [
            "View chapters organised by subject.",
            "Keep track of your syllabus.",
            "Identify chapters that need attention.",
            "Make exam preparation more organised."
        ]
    )

st.write("")
st.write("")
st.write("")

# --------------------FIRST STEP----------------
st.subheader("🚀 READY TO MAKE YOUR FIRST STRIDE?")
st.caption("Your journey towards smarter studying starts here.")

st.write("")

# Step 1 and Step 2
col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.markdown(
            "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
            "📝 01 — Plan Your Day"
            "</h4>",
            unsafe_allow_html=True
        )
        st.write(
            "Add tasks, set priorities and organise "
            "your daily goals using the Daily Planner."
        )

with col2:
    with st.container(border=True):
        st.markdown(
            "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
            "⏱️ 02 — Stay Focused"
            "</h4>",
            unsafe_allow_html=True
        )
        st.write(
            "Use focus sessions to build productive "
            "study habits and make the most of your time."
        )

# Step 3 and Step 4
col3, col4 = st.columns(2, gap="large")

with col3:
    with st.container(border=True):
        st.markdown(
            "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
            "🎓 03 — Prepare for Exams"
            "</h4>",
            unsafe_allow_html=True
        )
        st.write(
            "Create a personalised study timetable "
            "and keep track of your subject-wise chapters."
        )

with col4:
    with st.container(border=True):
        st.markdown(
            "<h4 style='margin-top: -10px; color: #8B9CFF;'>"
            "🏆 04 — Track Your Progress"
            "</h4>",
            unsafe_allow_html=True
        )
        st.write(
            "Earn XP, unlock achievements and monitor "
            "your progress as you reach your goals."
        )

st.write("")
st.write("")
st.write("")

# -----------END----------------
st.markdown("""
<style>
.stride-footer {
    background-color: rgba(139, 92, 246, 0.08);
    border: 1px solid rgba(139, 92, 246, 0.25);
    border-radius: 15px;
    padding: 20px;
    text-align: center;
}
</style>

<div class="stride-footer">
    <h4>Every big achievement begins with one small step.</h4>
    <p>PLAN SMARTER &nbsp; • &nbsp; FOCUS BETTER &nbsp; • &nbsp; ACHIEVE MORE</p>
</div>
""", unsafe_allow_html=True)