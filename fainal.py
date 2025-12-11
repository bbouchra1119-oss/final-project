import streamlit as st
st.header('st.hadit_Checher')
st.write("thinks you moust do today")
study= st.checkbox('study')


if "count" not in st.session_state:
    st.session_state.count =0


if st.button("clike me"):
    st.session_state.count += 1
    st.write(st.session_state.count)



