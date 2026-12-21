import streamlit as st
import pandas as pd
from magazyn import generuj_towary, przyjecie, wydanie

st.set_page_config(page_title="Zarządzanie Magazynem", layout="centered")
st.title("📦 System Zarządzania Magazynem (Kawiarnia)")

# KROK 1: Inicjalizacja danych w st.session_state (tylko raz na sesję użytkownika)
if "towary" not in st.session_state:
    st.session_state["towary"] = generuj_towary()

# KROK 2: Formularz operacji magazynowych
st.subheader("📥/📤 Dodaj lub Wydaj Towar")

with st.form(key="formularz_operacji", clear_on_submit=False):
    # Pobranie listy unikalnych nazw towarów, aby ułatwić użytkownikowi wpisywanie
    dostepne_nazwy = list(st.session_state["towary"]["nazwa"])
    
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="Wpisz nazwę np. Matcha Latte")
    ilosc_towaru = st.number_input("Ilość:", min_value=1, step=1, value=1)
    rodzaj_operacji = st.selectbox("Rodzaj operacji:", ["Przyjęcie", "Wydanie"])
    
    przycisk_zatwierdz = st.form_submit_button("Zatwierdź")
