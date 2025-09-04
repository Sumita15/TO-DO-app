import streamlit as st
from datetime import datetime
from utils import load_tasks, save_tasks, add_task, mark_done, delete_task

st.set_page_config(page_title="To-Do App", layout="centered")
st.title("To-Do App")

tasks = load_tasks()

# Input Form
with st.form("task_form"):
    task_text = st.text_input("Enter a task")
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    due_date = st.date_input("Due Date")
    submitted = st.form_submit_button("Add Task")
    if submitted and task_text.strip():
        add_task(tasks, task_text.strip(), priority, str(due_date))
        st.success("Task added successfully!")
        st.rerun()  

# Display Tasks
st.subheader("📋 Your Tasks")

if tasks:
    for i, t in enumerate(tasks):
        cols = st.columns([0.6, 0.15, 0.1, 0.15])
        task_display = f"{t['task']}  ({t['priority']}, Due: {t['due_date']})"
        if t["completed"]:
            task_display = f"✅ ~~{task_display}~~"

        with cols[0]:
            st.markdown(task_display)
        with cols[1]:
            if not t["completed"] and st.button("Done", key=f"done_{i}"):
                mark_done(tasks, i)
                st.rerun()
        with cols[2]:
            if st.button("🗑️ Delete", key=f"del_{i}"):
                delete_task(tasks, i)
                st.rerun()
else:
    st.info("No tasks yet. Add some!")

# Clear All
if st.button("🧹 Clear All Tasks"):
    tasks.clear()
    save_tasks(tasks)
    st.success("All tasks cleared!")
    st.rerun()
