import streamlit as st
import random
import statistics
import time

st.set_page_config(
    page_title="Math Adventure",
    page_icon="🎮",
    layout="centered"
)

# -----------------------
# Session State
# -----------------------
if "score" not in st.session_state:
    st.session_state.score = 0

if "xp" not in st.session_state:
    st.session_state.xp = 0

if "streak" not in st.session_state:
    st.session_state.streak = 0

if "level" not in st.session_state:
    st.session_state.level = 1

if "question" not in st.session_state:
    st.session_state.question = {}

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()


# -----------------------
# Question Generator
# -----------------------
def create_question():

    level = st.session_state.level

    size = min(5 + level, 12)

    data = [random.randint(1, level * 15) for _ in range(size)]

    qtype = random.choice(["Mean", "Median", "Mode"])

    if qtype == "Mode":
        repeated = random.choice(data)
        data.extend([repeated, repeated])
        random.shuffle(data)

    if qtype == "Mean":
        correct = round(sum(data) / len(data), 1)

    elif qtype == "Median":
        correct = statistics.median(data)

    else:
        correct = statistics.mode(data)

    options = [correct]

    while len(options) < 4:
        fake = round(correct + random.randint(-10, 10), 1)

        if fake != correct:
            options.append(fake)

    random.shuffle(options)

    st.session_state.question = {
        "data": data,
        "type": qtype,
        "correct": correct,
        "options": options
    }

    st.session_state.start_time = time.time()


if not st.session_state.question:
    create_question()


# -----------------------
# Header
# -----------------------
st.title("🎮 Math Adventure")

col1, col2, col3, col4 = st.columns(4)

col1.metric("⭐ Score", st.session_state.score)
col2.metric("💎 XP", st.session_state.xp)
col3.metric("🔥 Streak", st.session_state.streak)
col4.metric("🏆 Level", st.session_state.level)

st.divider()

# -----------------------
# Timer
# -----------------------
TIME_LIMIT = 15

elapsed = int(time.time() - st.session_state.start_time)
remaining = max(0, TIME_LIMIT - elapsed)

st.progress(remaining / TIME_LIMIT)
st.write(f"⏱️ Time Remaining: {remaining} sec")

if remaining == 0:
    st.error("⏰ Time's up!")

    st.session_state.streak = 0
    create_question()
    st.rerun()

# -----------------------
# Question
# -----------------------
question = st.session_state.question

st.subheader(
    f"Find the {question['type']}"
)

st.info(f"Numbers: {question['data']}")

choice = st.radio(
    "Choose the correct answer:",
    question["options"]
)

# -----------------------
# Submit
# -----------------------
if st.button("🚀 Submit"):

    if choice == question["correct"]:

        bonus = 10

        st.session_state.streak += 1

        if st.session_state.streak >= 3:
            bonus += 5

        st.session_state.score += bonus
        st.session_state.xp += 15

        st.success("🎉 Correct!")
        st.balloons()

    else:

        st.error(
            f"❌ Wrong! Correct answer was {question['correct']}"
        )

        st.session_state.streak = 0

    # Level Up
    if st.session_state.xp >= st.session_state.level * 100:
        st.session_state.level += 1
        st.success(
            f"🏆 LEVEL UP! Welcome to Level {st.session_state.level}"
        )

    create_question()
    st.rerun()

# -----------------------
# Achievements
# -----------------------
st.divider()
st.subheader("🏅 Achievements")

if st.session_state.score >= 50:
    st.success("🥉 Bronze Statistician")

if st.session_state.score >= 150:
    st.success("🥈 Silver Statistician")

if st.session_state.score >= 300:
    st.success("🥇 Gold Statistician")

if st.session_state.streak >= 5:
    st.success("🔥 Hot Streak Master")

# -----------------------
# Instructions
# -----------------------
with st.expander("📖 How to Play"):
    st.write("""
    🎯 Solve Mean, Median, and Mode questions.

    ⭐ Gain points for correct answers.

    💎 Earn XP and level up.

    🔥 Build streaks for bonus rewards.

    ⏱️ Answer before the timer runs out.

    🏆 Unlock achievements and become a Math Master!
    """)
