import random
import pandas as pd

def generuj_towary(seed=42):
    """
    Generuje początkowy stan magazynu z 7 przykładowymi produktami spożywczymi/kawiarnianymi.
    Zapewnia powtarzalność dzięki użyciu ziarna (seed).
    """
    rng = random.Random(seed)
    produkty = [
        "Matcha Latte", "Matcha Cherry", "Hojicha", "Czarna Herbata", 
        "Matcha Podlaska", "Zielona Herbata", "Syrop Waniliowy"
    ]
    dane = []
    for prod in produkty:
        # Losowa liczba sztuk od 5 do 30
        ilosc = rng.randint(5, 30)
        dane.append({"nazwa": prod, "liczba": ilosc})
    
    # Tworzymy DataFrame o kolumnach dokładnie "nazwa" i "liczba"
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    """
    Przyjmuje towar do magazynu. Zwraca nowy, zmodyfikowany DataFrame.
    Działa na kopii danych (df.copy()).
    """
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")
    
    df_kopia = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    # Sprawdzamy czy towar już istnieje w magazynie (ignorujemy wielkość liter)
    maska = df_kopia["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    
    if maska.any():
        # Zwiększamy liczbę sztuk istniejącego towaru
        indeks = df_kopia[maska].index[0]
        obecna_ilosc = df_kopia.at[indeks, "liczba"]
        df_kopia.at[indeks, "liczba"] = obecna_ilosc + n
    else:
        # Dodajemy zupełnie nowy towar za pomocą pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_znormalizowana, "liczba": n}])
        df_kopia = pd.concat([df_kopia, nowy_wiersz], ignore_index=True)
        
    return df_kopia

def wydanie(df, nazwa, n):
    """
    Wydaje towar z magazynu. Zwraca nowy, zmodyfikowany DataFrame.
    Zgłasza ValueError, jeśli towaru nie ma lub jego stan jest niewystarczający.
    """
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera.")
        
    df_kopia = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    maska = df_kopia["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    
    if not maska.any():
        raise ValueError(f"Towar '{nazwa_znormalizowana}' nie istnieje w magazynie.")
        
    indeks = df_kopia[maska].index[0]
    obecna_ilosc = df_kopia.at[indeks, "liczba"]
    
    if obecna_ilosc < n:
        raise ValueError(f"Brak wystarczającej ilości towaru. Dostępne: {obecna_ilosc}, żądane: {n}.")
        
    # Zmniejszamy ilość towaru w magazynie (stan może spaść do 0, ale nie usunie towaru z tabeli)
    df_kopia.at[indeks, "liczba"] = obecna_ilosc - n
    return df_kopia

# ==================== PLIK: app.py ====================
# Ten plik odpowiada za interfejs graficzny w Streamlit.
# Do uruchomienia lokalnie: streamlit run app.py

"""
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

# KROK 3: Obsługa wysłania formularza
if przycisk_zatwierdz:
    if not nazwa_towaru.strip():
        st.error("⚠️ Nazwa towaru nie może być pusta!")
    else:
        try:
            if rodzaj_operacji == "Przyjęcie":
                # Wykonujemy przyjęcie i zapisujemy wynik w st.session_state
                st.session_state["towary"] = przyjecie(st.session_state["towary"], nazwa_towaru, ilosc_towaru)
                st.success(f"✅ Pomyślnie przyjęto {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
            
            elif rodzaj_operacji == "Wydanie":
                # Wykonujemy wydanie i zapisujemy wynik w st.session_state
                st.session_state["towary"] = wydanie(st.session_state["towary"], nazwa_towaru, ilosc_towaru)
                st.success(f"✅ Pomyślnie wydano {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
        
        except ValueError as e:
            # Pokazujemy czytelny błąd użytkownikowi
            st.error(f"❌ Błąd: {e}")

# KROK 4: Wyświetlenie aktualnego stanu magazynu
st.subheader("📊 Aktualny Stan Magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True, hide_index=True)
"""


