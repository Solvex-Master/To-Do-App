import  streamlit as st
from streamlit import session_state

import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)

todos = functions.get_todos()

st.title("Todo App")
st.subheader("Welcome")
st.write("This app was made to help YOU do what you need to-do ;)")


for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        st.rerun()

st.text_input(label="", placeholder="Type in a To-Do...",
              on_change=add_todo, key='new_todo')