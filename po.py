import streamlit as st
st.set_page_config(
    page_title="Daily Habit Tracker",
    page_icon="✅"
)


DAILY_HABITS = [
    "Drink Water (8 glasses)",
    "pray on time",
    "Study for (40 min)",
    "Take a walk (30 min)",
    "Read for 10 minutes"
]


st.title("☀️ Daily Habit Tracker")
st.markdown("Welcome! Check off the habits you've completed today and get instant feedback.")
st.markdown("---")


habit_status = {}

st.header("🎯 My Daily Goals")


for habit in DAILY_HABITS:
    
    is_completed = st.checkbox(habit, key=habit) 
    habit_status[habit] = is_completed


total_habits = len(DAILY_HABITS)
completed_habits = sum(habit_status.values()) 


if total_habits > 0:
    completion_percentage = (completed_habits / total_habits) * 100
else:
    completion_percentage = 0

st.markdown("---")
st.subheader("📊 Your Progress")
st.progress(completion_percentage / 100) 



if completed_habits == total_habits:
    st.balloons() 
    st.success(f"🥳 Congratulations! You crushed it and completed all {total_habits} habits today!")
elif completed_habits > 0:
   
    st.info(f"You completed **{completed_habits}** out of **{total_habits}** habits today! Great job!")
    st.markdown("Keep going! Just a few more to go.")
else:
    st.warning("You haven't checked any habits yet. Time to get started!")

st.markdown("---")
st.caption("Note: This app does not save any data. Refreshing the page will reset your progress.")