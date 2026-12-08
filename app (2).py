import datetime
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Merry Christmas", page_icon="🎄", layout="centered")

# Festive header decorations
st.markdown(
    """
    <div style="text-align:center; font-size:1.5rem; letter-spacing:0.4rem; margin-bottom:0.25rem;">
        🔴 🟢 ✨ 🔴 🟢 ✨ 🔴 🟢
    </div>
    """,
    unsafe_allow_html=True,
)
st.title("🎄 Merry Christmas!")
st.markdown("Create a personalized greeting, check the countdown, and track your holiday gift list.")

# Festive holiday music player
st.subheader("🎶 Holiday Music")
song_path = Path(_file_).parent / "christmas_song.mp3"

if song_path.exists():
    autoplay_music = st.checkbox("Autoplay when ready", value=False)
    st.audio(str(song_path), autoplay=autoplay_music)
else:
    st.info(
        "Place your saved song file as christmas_song.mp3 inside the christmas_site folder to play it here."
    )

# Festive tree & decoration banner
decor_style = st.radio(
    "Decorations Style",
    ["Classic Tree & Lights", "Winter Wonderland", "Santa's Workshop"],
    horizontal=True,
)

banners = {
    "Classic Tree & Lights": "🌟\n        🎄\n       🎄🎄\n      🎄🎄🎄\n        🟫",
    "Winter Wonderland": "❄️  ✨  ❄️\n      🎄\n     ❄️🎄❄️\n    🎄🎄🎄\n      🟫",
    "Santa's Workshop": "🎅  🎁  🔔\n      🎄\n     🎄🎁🎄\n    🎄🎄🎄🎄\n      🟫",
}

st.code(banners[decor_style], language=None)

# Holiday greeting generator
st.subheader("💌 Holiday Greeting")
name = st.text_input("Recipient Name", placeholder="Enter a name...")
theme = st.selectbox(
    "Holiday Message Style",
    ["Warm & Classic", "Joyful & Bright", "Cozy & Peaceful"],
)

messages = {
    "Warm & Classic": "Wishing {target} a joyful Christmas filled with warmth, laughter, and cheer!",
    "Joyful & Bright": "Merry Christmas, {target}! May your holidays sparkle with good health and happiness!",
    "Cozy & Peaceful": "Sending peaceful, cozy holiday wishes to {target} and family this season.",
}

target_label = name.strip() if name.strip() else "you and yours"

if st.button("Send Holiday Cheer"):
    st.success(messages[theme].format(target=target_label))
    st.snow()

st.divider()

# Holiday gift list
st.subheader("🎁 Holiday Gift List")

if "gifts" not in st.session_state:
    st.session_state.gifts = [
        {"item": "Wool socks for Grandma", "bought": False},
        {"item": "Board game night bundle", "bought": True},
    ]

with st.form("add_gift_form", clear_on_submit=True):
    new_gift = st.text_input("Add a gift idea", placeholder="e.g., Cozy mug or storybook...")
    submitted = st.form_submit_button("Add Gift")
    if submitted and new_gift.strip():
        st.session_state.gifts.append({"item": new_gift.strip(), "bought": False})

for idx, gift in enumerate(st.session_state.gifts):
    checked = st.checkbox(
        gift["item"],
        value=gift["bought"],
        key=f"gift_{idx}",
    )
    st.session_state.gifts[idx]["bought"] = checked

bought_count = sum(1 for g in st.session_state.gifts if g["bought"])
total_count = len(st.session_state.gifts)
st.caption(f"Gifts wrapped/bought: {bought_count} of {total_count}")

if st.button("Clear Bought Gifts"):
    st.session_state.gifts = [g for g in st.session_state.gifts if not g["bought"]]
    st.rerun()

st.divider()

# Countdown to Christmas
today = datetime.date.today()
christmas = datetime.date(today.year, 12, 25)
if today > christmas:
    christmas = datetime.date(today.year + 1, 12, 25)

days_left = (christmas - today).days

if days_left == 0:
    st.subheader("🎅 Today is Christmas Day! Merry Christmas!")
    st.balloons()
else:
    st.metric(label="Days Until Christmas (Dec 25)", value=days_left)