import streamlit as st
import random
import statistics

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Statistics Kingdom RPG",
    page_icon="⚔️",
    layout="wide"
)

# =====================================================
# CSS
# =====================================================
st.markdown("""
<style>

.stApp{
    background:linear-gradient(
    -45deg,
    #0f172a,
    #1e293b,
    #312e81,
    #4c1d95);
    background-size:400% 400%;
    animation:bg 15s ease infinite;
}

@keyframes bg{
0%{background-position:0% 50%;}
50%{background-position:100% 50%;}
100%{background-position:0% 50%;}
}

.main-title{
    text-align:center;
    color:white;
    font-size:60px;
    font-weight:900;
    text-shadow:0px 0px 20px cyan;
}

.glass{
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(12px);
    border-radius:20px;
    padding:20px;
    margin-top:10px;
    border:1px solid rgba(255,255,255,0.2);
}

.stat-card{
    background:rgba(255,255,255,0.1);
    padding:20px;
    border-radius:15px;
    text-align:center;
    color:white;
    font-size:22px;
    font-weight:bold;
}

.monster{
    text-align:center;
    font-size:120px;
    animation:shake 1.5s infinite;
}

@keyframes shake{
0%{transform:translateX(0);}
25%{transform:translateX(-5px);}
50%{transform:translateX(5px);}
75%{transform:translateX(-5px);}
100%{transform:translateX(0);}
}

.question-box{
    color:white;
    text-align:center;
    font-size:30px;
    font-weight:bold;
}

.number-box{
    color:#f8fafc;
    text-align:center;
    font-size:24px;
    padding:15px;
}

.story{
    color:white;
    text-align:center;
    font-size:28px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================
defaults = {
    "player_name":"Hero",
    "avatar":"🧙",
    "level":1,
    "xp":0,
    "coins":0,
    "score":0,
    "streak":0,
    "player_hp":100,
    "monster_hp":100,
    "monster_name":"Goblin",
    "world":"Forest of Mean",
    "question":{}
}

for k,v in defaults.items():
    if k not in st.session_state:
        st.session_state[k]=v

# =====================================================
# AVATAR SELECTION
# =====================================================
if "avatar_selected" not in st.session_state:

    st.title("🎮 Create Your Hero")

    name = st.text_input("Hero Name")

    avatar = st.selectbox(
        "Choose Avatar",
        ["🧙","🤖","🦸","🐱","🧝"]
    )

    if st.button("Start Adventure"):

        st.session_state.player_name = name or "Hero"
        st.session_state.avatar = avatar
        st.session_state.avatar_selected = True
        st.rerun()

    st.stop()

# =====================================================
# WORLDS
# =====================================================
def get_world():

    lvl = st.session_state.level

    if lvl <= 5:
        return "🌳 Forest of Mean"

    elif lvl <= 10:
        return "🌋 Volcano of Median"

    elif lvl <= 15:
        return "❄️ Ice Cave of Mode"

    else:
        return "🏰 Castle of Statistics"

st.session_state.world = get_world()

# =====================================================
# MONSTERS
# =====================================================
forest = ["Goblin","Wolf","Slime"]
volcano = ["Fire Beast","Lava Orc","Magma Troll"]
ice = ["Ice Dragon","Snow Giant","Frost Spirit"]
castle = ["Dark Knight","Chaos Mage","Shadow King"]

def random_monster():

    lvl = st.session_state.level

    if lvl <=5:
        return random.choice(forest)

    elif lvl <=10:
        return random.choice(volcano)

    elif lvl <=15:
        return random.choice(ice)

    else:
        return random.choice(castle)

# =====================================================
# QUESTION GENERATOR
# =====================================================
def generate_question():

    level = st.session_state.level

    size = min(5 + level, 12)

    data = [
        random.randint(
            1,
            level*15
        )
        for _ in range(size)
    ]

    qtype = random.choice(
        ["Mean","Median","Mode"]
    )

    if qtype == "Mode":

        repeated = random.choice(data)

        data.extend([
            repeated,
            repeated
        ])

        random.shuffle(data)

    if qtype == "Mean":

        correct = round(
            sum(data)/len(data),
            1
        )

    elif qtype == "Median":

        correct = statistics.median(data)

    else:

        correct = statistics.mode(data)

    options = [correct]

    while len(options) < 4:

        fake = round(
            correct + random.randint(-10,10),
            1
        )

        if fake not in options:
            options.append(fake)

    random.shuffle(options)

    st.session_state.question = {
        "data":data,
        "type":qtype,
        "correct":correct,
        "options":options
    }

if st.session_state.question == {}:
    generate_question()

# =====================================================
# TITLE
# =====================================================
st.markdown("""
<div class='main-title'>
⚔️ Statistics Kingdom RPG ⚔️
</div>
""", unsafe_allow_html=True)

# =====================================================
# WORLD DISPLAY
# =====================================================
st.markdown(f"""
<div class='story'>
Current World: {st.session_state.world}
</div>
""", unsafe_allow_html=True)

# =====================================================
# PLAYER PANEL
# =====================================================
c1,c2,c3,c4,c5 = st.columns(5)

with c1:
    st.markdown(
        f"<div class='stat-card'>{st.session_state.avatar}<br>{st.session_state.player_name}</div>",
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        f"<div class='stat-card'>⭐ Score<br>{st.session_state.score}</div>",
        unsafe_allow_html=True
    )

with c3:
    st.markdown(
        f"<div class='stat-card'>💎 XP<br>{st.session_state.xp}</div>",
        unsafe_allow_html=True
    )

with c4:
    st.markdown(
        f"<div class='stat-card'>💰 Coins<br>{st.session_state.coins}</div>",
        unsafe_allow_html=True
    )

with c5:
    st.markdown(
        f"<div class='stat-card'>🏆 Level<br>{st.session_state.level}</div>",
        unsafe_allow_html=True
    )

# =====================================================
# BATTLE AREA
# =====================================================
left,right = st.columns(2)

with left:

    st.subheader("❤️ Hero")

    st.progress(
        st.session_state.player_hp/100
    )

    st.write(
        f"HP: {st.session_state.player_hp}/100"
    )

with right:

    st.subheader(
        f"👹 {st.session_state.monster_name}"
    )

    st.progress(
        st.session_state.monster_hp/100
    )

    st.write(
        f"HP: {st.session_state.monster_hp}/100"
    )

st.markdown("""
<div class='monster'>
👹
</div>
""", unsafe_allow_html=True)

# =====================================================
# STORY EVENTS
# =====================================================
events = [
    "👾 A monster blocks your path!",
    "🗝️ Solve the puzzle to continue!",
    "🏴‍☠️ Treasure lies ahead!",
    "⚡ The kingdom needs your help!",
    "🐉 Danger approaches!"
]

st.markdown(
    f"<div class='story'>{random.choice(events)}</div>",
    unsafe_allow_html=True
)

# =====================================================
# QUESTION DISPLAY
# =====================================================
q = st.session_state.question

st.markdown(f"""
<div class='glass'>
<div class='question-box'>
Find the {q['type']}
</div>

<div class='number-box'>
{', '.join(map(str,q['data']))}
</div>
</div>
""", unsafe_allow_html=True)

answer = st.radio(
    "Choose Answer",
    q["options"]
)

# =====================================================
# ATTACK BUTTON
# =====================================================
if st.button("⚔️ Attack"):

    if answer == q["correct"]:

        damage = random.randint(15,30)

        st.session_state.monster_hp -= damage
        st.session_state.score += 10
        st.session_state.xp += 20
        st.session_state.coins += 5
        st.session_state.streak += 1

        st.success(
            f"Critical Hit! {damage} damage!"
        )

        st.balloons()

    else:

        damage = random.randint(10,20)

        st.session_state.player_hp -= damage
        st.session_state.streak = 0

        st.error(
            f"Monster attacks! {damage} damage!"
        )

        st.info(
            f"Correct Answer: {q['correct']}"
        )

    if st.session_state.monster_hp <= 0:

        st.success(
            "Monster Defeated!"
        )

        st.session_state.level += 1
        st.session_state.coins += 25
        st.session_state.xp += 50

        st.session_state.monster_hp = 100
        st.session_state.monster_name = random_monster()

    if st.session_state.player_hp <= 0:

        st.error("GAME OVER")

        for k,v in defaults.items():
            st.session_state[k]=v

    generate_question()
    st.rerun()

# =====================================================
# XP BAR
# =====================================================
needed = st.session_state.level * 100

progress = min(
    st.session_state.xp/needed,
    1.0
)

st.subheader("💎 Level Progress")
st.progress(progress)

# =====================================================
# ACHIEVEMENTS
# =====================================================
st.subheader("🏅 Achievements")

if st.session_state.score >= 100:
    st.success("🥉 Bronze Hero")

if st.session_state.score >= 300:
    st.success("🥈 Silver Hero")

if st.session_state.score >= 600:
    st.success("🥇 Gold Hero")

if st.session_state.streak >= 5:
    st.success("🔥 Streak Master")

# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:

    st.title("📖 Guide")

    st.markdown("""
### Mean
Average of all numbers

### Median
Middle value

### Mode
Most frequent value

### Goal
Defeat monsters and save the kingdom.
""")
