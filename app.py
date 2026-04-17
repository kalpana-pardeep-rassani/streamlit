import streamlit as st
import sqlite3
import pandas as pd

# --- DATABASE SETUP ---
conn = sqlite3.connect('tasks.db', check_same_thread=False)
c = conn.cursor()

def create_table():
    c.execute('CREATE TABLE IF NOT EXISTS tasktable(task TEXT, status TEXT, date DATE)')

def add_data(task, status, date):
    c.execute('INSERT INTO tasktable(task, status, date) VALUES (?,?,?)', (task, status, date))
    conn.commit()

def view_all_tasks():
    c.execute('SELECT * FROM tasktable')
    return c.fetchall()

def delete_task(task):
    c.execute('DELETE FROM tasktable WHERE task=?', (task,))
    conn.commit()

# --- APP UI ---
def main():
    st.set_page_config(page_title="Python Task Manager", layout="centered")
    st.title("📋 Simple Task Tracker")
    create_table()

    menu = ["Create", "View", "Manage"]
    choice = st.sidebar.selectbox("Navigation", menu)

    if choice == "Create":
        st.subheader("Add a New Task")
        col1, col2 = st.columns(2)
        
        with col1:
            task = st.text_area("Task Description")
        with col2:
            status = st.selectbox("Status", ["To Do", "In Progress", "Done"])
            date = st.date_input("Due Date")
        
        if st.button("Add Task"):
            add_data(task, status, date)
            st.success(f"Added Task: {task}")

    elif choice == "View":
        st.subheader("Your Task List")
        result = view_all_tasks()
        df = pd.DataFrame(result, columns=['Task', 'Status', 'Due Date'])
        st.dataframe(df, use_container_width=True)

    elif choice == "Manage":
        st.subheader("Edit or Delete Tasks")
        result = view_all_tasks()
        df = pd.DataFrame(result, columns=['Task', 'Status', 'Due Date'])
        
        list_of_tasks = [i[0] for i in result]
        selected_task = st.selectbox("Select Task to Remove", list_of_tasks)
        
        if st.button("Delete Task"):
            delete_task(selected_task)
            st.warning(f"Deleted: {selected_task}")
            st.rerun()

if __name__ == '__main__':
    main()