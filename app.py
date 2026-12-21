import streamlit as st
import pandas as pd
from magazyn import generuj_towary, przyjecie, wydanie

st.set_page_config(page_title="Różowy Magazyn Kawiarni", layout="centered")

# --- RÓŻOWY MOTYW WIZUALNY --- 
# Dodajemy niestandardowy kod CSS, aby nadać aplikacji unikalny, różowy wygląd.
st.markdown("""
    <style>
    .main {
        background-color: #FFF0F5; /* LavenderBlush - jasnoróżowe tło */
    }
    h1, h2, h3 {
        color: #DB7093 !important; /* PaleVioletRed - ciemnoróżowe nagłówki */
    }
    .stButton>button {
        background-color: #FF69B4 !important; /* HotPink - różowy przycisk */
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
    }
    .stButton>button:hover {
        background-color: #FF1493 !important; /* DeepPink - ciemniejszy różowy po najechaniu */
        color: white !important;
    }
    div[data-testid="stForm"] {
        border: 2px solid #FFB6C1 !important; /* LightPink - różowe obramowanie formularza */
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌸 Różowy System Zarządzania Magazynem 🌸")
st.write("Witaj w kawiarnianym panelu administracyjnym!")

# KROK 1: Inicjalizacja danych w st.session_state (tylko raz na sesję użytkownika)
if "towary" not in st.session_state:
    st.session_state["towary"] = generuj_towary()

# KROK 2: Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji Magazynowych")
st.info("Wypełnij poniższe pola, aby zaktualizować stany magazynowe produktów.")

with st.form(key="formularz_operacji", clear_on_submit=False):
    # Pomocna podpowiedź z listą aktualnie zarejestrowanych produktów
    dostepne_nazwy = ", ".join(st.session_state["towary"]["nazwa"].tolist())
    st.write(f"**Zarejestrowane produkty:** {dostepne_nazwy}")
    
    nazwa_towaru = st.text_input(
        "Nazwa towaru:", 
        placeholder="Wpisz nazwę (np. Matcha Latte, Hojicha)",
        help="Wpisz nazwę istniejącego towaru lub podaj nową nazwę przy przyjęciu."
    )
    
    ilosc_towaru = st.number_input(
        "Ilość (sztuki):", 
        min_value=1, 
        step=1, 
        value=1,
        help="Podaj liczbę całkowitą większą od zera."
    )
    
    rodzaj_operacji = st.selectbox(
        "Wybierz rodzaj operacji:", 
        ["Przyjęcie", "Wydanie"],
        help="Przyjęcie zwiększy stan lub doda produkt. Wydanie pomniejszy zapasy."
    )
    
    przycisk_zatwierdz = st.form_submit_button("Zatwierdź i Zastosuj")

# KROK 3: Obsługa wysłania formularza i walidacja danych
if przycisk_zatwierdz:
    if not nazwa_towaru.strip():
        st.error("⚠️ Błąd: Nazwa towaru nie może pozostać pusta!")
    else:
        try:
            nazwa_wyczyszczona = nazwa_towaru.strip()
            if rodzaj_operacji == "Przyjęcie":
                st.session_state["towary"] = przyjecie(st.session_state["towary"], nazwa_wyczyszczona, ilosc_towaru)
                st.success(f"💖 Pomyślnie przyjęto do magazynu: {ilosc_towaru} szt. towaru '{nazwa_wyczyszczona}'.")
            
            elif rodzaj_operacji == "Wydanie":
                st.session_state["towary"] = wydanie(st.session_state["towary"], nazwa_wyczyszczona, ilosc_towaru)
                st.success(f
