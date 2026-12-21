# ==================== PLIK: magazyn.py ====================
# Ten plik zawiera wyłącznie logiczną część naszej aplikacji magazynowej.
# Działa na strukturach danych pandas.DataFrame i nie korzysta ze Streamlit.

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

# ==================== PLIK: requirements.txt ====================
# streamlit
# pandas

# ==================== WYJAŚNIENIA SPECYFIKI STREAMLIT ====================
"""
1. Dlaczego Streamlit przy każdym kliknięciu uruchamia skrypt od nowa?
   Streamlit opiera się na architekturze typu 'server-side scripting'. W przeciwieństwie do tradycyjnych frameworków
   webowych, każda interakcja użytkownika (kliknięcie przycisku, zmiana wartości w formularzu) powoduje przesłanie
   zdarzenia do serwera, który uruchamia cały plik app.py od góry do dołu. Dzięki temu kod może być bardzo prosty i liniowy.

2. Co przechowuje st.session_state?
   Ponieważ skrypt uruchamia się od nowa przy każdej akcji, wszystkie zwykłe zmienne lokalne uległyby zresetowaniu.
   `st.session_state` to specjalny słownik w pamięci serwera przypisany do danej sesji (karty przeglądarki użytkownika).
   Przechowuje on dane, które muszą przetrwać pomiędzy kolejnymi uruchomieniami skryptu - w naszym przypadku aktualny DataFrame z towarami.

3. Co się stanie po odświeżeniu strony?
   Odświeżenie strony (np. klawiszem F5) powoduje utworzenie całkowicie nowej sesji na serwerze. Cały stary obiekt
   `st.session_state` dla tej karty zostaje usunięty, a aplikacja inicjalizuje się od nowa, generując domyślną listę towarów.
   Dane nie są trwałe i znikną bezpowrotnie, ponieważ etap 1 nie zakłada zapisu na dysk ani do bazy danych.
"""

# ==================== SCENARIUSZE TESTOWE (RĘCZNE) ====================
"""
PRZYPADEK 1: Przyjęcie nowego towaru (którego nie ma na liście)
- Wpisz w pole 'Towar': 'Ciastko Czekoladowe'
- Ustaw ilość na: 5
- Wybierz operację: 'Przyjęcie' i kliknij zatwierdź.
- Oczekiwany rezultat: Na dole tabeli pojawia się nowy wiersz: 'Ciastko Czekoladowe' w liczbie 5 sztuk.

PRZYPADEK 2: Przyjęcie istniejącego towaru
- Wpisz w pole 'Towar': 'Hojicha'
- Ustaw ilość na: 10
- Wybierz operację: 'Przyjęcie' i kliknij zatwierdź.
- Oczekiwany rezultat: Wiersz z produktem 'Hojicha' zwiększa swoją wartość liczbową o 10 (np. z 21 na 31).

PRZYPADEK 3: Wydanie ostatniej sztuki (zejście do zera)
- Sprawdź początkową ilość dla 'Matcha Podlaska' (np. 15 szt.).
- Wpisz w pole 'Towar': 'Matcha Podlaska'
- Ustaw ilość na dokładnie taką, jaka jest wyświetlona w tabeli (np. 15).
- Wybierz operację: 'Wydanie' i kliknij zatwierdź.
- Oczekiwany rezultat: Stan towaru zmienia się na 0. Towar pozostaje widoczny w tabeli z liczbą 0.

PRZYPADEK 4: Próba wydania towaru, którego nie ma
- Wpisz w pole 'Towar': 'Kawa po turecku'
- Ustaw ilość na: 2
- Wybierz operację: 'Wydanie' i kliknij zatwierdź.
- Oczekiwany rezultat: Nad tabelą pojawia się czerwony komunikat błędu (st.error): "Błąd: Towar 'Kawa po turecku' nie istnieje w magazynie."
"""
