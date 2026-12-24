from mathparse import mathparse
import streamlit as st


st.title('Калькулятор')
st.write('Введите выражение:')
col1, col2, col3, col4 = st.columns(4, gap="xxsmall")


def add_digit(digit):
    st.session_state.equasion += str(digit)
    
def solve():
    if not st.session_state.equasion.strip():
        st.session_state.equasion = ''
    elif st.session_state.equasion.isalpha():
        st.session_state.equasion = 'Ошибка. В строке есть буква'
    else:
        try:
            result = mathparse.parse(st.session_state.equasion)
            st.session_state.equasion = str(result)
            return result
        except:
            st.session_state.equasion = 'Ошибка'    
    
equasion = st.text_input('Введите выражение:', key = 'equasion', on_change=solve)

def deletion():
    st.session_state.equasion = ''
def invertor():
    if not st.session_state.equasion.strip():
            st.session_state.equasion = ''
    elif st.session_state.equasion.isalpha():
        st.session_state.equasion = 'Ошибка. В строке есть буква'
    else:
            try:
                result = mathparse.parse(st.session_state.equasion) * -1
                st.session_state.equasion = str(result)
                return result
            except:
                st.session_state.equasion = 'Ошибка'    

preview = ""

eq = st.session_state.equasion
if eq and eq != 'Ошибка':
    try:
        res = mathparse.parse(eq.replace(',', '.'))
        if str(res) != eq.replace(',', '.'):
            preview = f"= {res}"
    except Exception:
        preview = ""

st.caption(preview if preview else " ")

with col1:
    number7 = st.button('7', width="stretch", on_click=add_digit, args=("7",))
    number4 = st.button('4', width="stretch", on_click=add_digit, args=("4",))
    number1 = st.button('1', width="stretch", on_click=add_digit, args=("1",))
    invertorbutton = st.button('+/-', width="stretch", on_click=invertor, args=())
    deletionbutton = st.button('C', width="stretch", on_click=deletion)
    deletionbutton1 = st.button('C1', width="stretch", on_click=lambda: st.session_state.update({"equasion": ''}))
    
with col2:
    number8 = st.button('8', width="stretch", on_click=add_digit, args=("8",))
    number5 = st.button('5', width="stretch", on_click=add_digit, args=("5",))
    number2 = st.button('2', width="stretch", on_click=add_digit, args=("2",))
    number0 = st.button('0', width="stretch", on_click=add_digit, args=("0",))
    
with col3:
    number9 = st.button('9', width="stretch", on_click=add_digit, args=("9",))
    number6 = st.button('6', width="stretch", on_click=add_digit, args=("6",))
    number3 = st.button('3', width="stretch", on_click=add_digit, args=("3",))
    zapyataya = st.button(',', width="stretch", on_click=add_digit, args=(","))
    
with col4:
    division = st.button('/', on_click=add_digit, args=("/",))
    multiplication = st.button('*', on_click=add_digit, args=("*",))
    minus = st.button('-', on_click=add_digit, args=("-",))
    plus = st.button('+', on_click=add_digit, args=("+",))
    enter = st.button('=', on_click=solve, args=())