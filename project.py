import streamlit as st

st.header('✔️ Habit Checker')

st.write("Things i must do today:")

study = st.checkbox('Study')
read = st.checkbox('Read 20 pages')
exercise = st.checkbox('Exercise')
pray_on_time = st.checkbox('Pray on time')


if "must do" not in st.session_state:
    st.session_state.mustdo = 0

if st.button("I did it"):
    st.session_state.mustdo += 1
    st.write(st.session_state.mustdo)



all_tasks_are_done = study and read and exercise and pray_on_time
if all_tasks_are_done :
    st.success("🎉 Congratulations All tasks completed! Great job! ✔️")