import streamlit as st
from agent_logic import tracker_agent, coach_agent

st.title("🤖 Agentic Health Coach")

steps = st.number_input("Steps today", min_value=0)
calories = st.number_input("Calories burned", min_value=0)

if st.button("Submit"):
    memory = tracker_agent(steps, calories)
    persona, insight, goal = coach_agent(memory)

    st.success("Tracker Agent: data stored")
    st.write(f"**Coach persona:** {persona}")
    st.write(insight)
    st.metric("Tomorrow’s step goal", goal)
