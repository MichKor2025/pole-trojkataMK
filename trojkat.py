import streamlit as st
import sympy as sp


# --- FUNKCJE POMOCNICZE ---
def parse_input(val_str):
    """Zmienia tekst (np. 'sqrt(2)' lub '3') na dokładny symbol matematyczny."""
    try:
        # sympify automatycznie rozumie 'sqrt', ułamki i liczby całkowite
        return sp.sympify(val_str)
    except:
        return None


def sprawdz_trojkat(a, b, c):
    """Sprawdza warunek trójkąta, zamieniając symbole na liczby tylko na czas testu."""
    af = float(a.evalf())
    bf = float(b.evalf())
    cf = float(c.evalf())
    return af + bf > cf and af + cf > bf and bf + cf > af


# --- KONFIGURACJA STRONY ---
st.set_page_config(page_title="Dokładny Kalkulator Pola", page_icon="📐", layout="wide")

st.title("📐 Kalkulator Pola Trójkąta (Dokładne Wartości)")
st.markdown(
    "Ten kalkulator nie zaokrągla! Wpisz **`sqrt(2)`** dla $\sqrt{2}$, **`3/2`** dla ułamka lub po prostu **`5`**.")

# --- MENU BOCZNE ---
st.sidebar.markdown("### Co wiesz o swoim trójkącie?")
metoda = st.sidebar.radio(
    "Wybierz zestaw danych:",
    (
        "1. Podstawa i wysokość",
        "2. Dwa boki i kąt (wzór z sinusem)",
        "3. Trzy boki (Wzór Herona)",
        "4. Trzy boki (Twierdzenie cosinusów)"
    )
)

st.write("---")

# --- METODA 1: Podstawa i wysokość ---
if metoda == "1. Podstawa i wysokość":
    st.header("Metoda 1: Tradycyjny wzór")
    col1, col2 = st.columns(2)
    with col1:
        a_str = st.text_input("Długość podstawy (a)", value="4")
    with col2:
        h_str = st.text_input("Wysokość (h)", value="sqrt(3)")

    a = parse_input(a_str)
    h = parse_input(h_str)

    if a and h:
        # Obliczenia symboliczne: P = 1/2 * a * h
        pole = sp.simplify(sp.Rational(1, 2) * a * h)
        st.success("**Dokładne pole trójkąta:**")
        st.latex(f"P = {sp.latex(pole)}")
        st.caption(f"W przybliżeniu: {float(pole.evalf()):.4f}")

# --- METODA 2: Sinus ---
elif metoda == "2. Dwa boki i kąt (wzór z sinusem)":
    st.header("Metoda 2: Wzór trygonometryczny")
    col1, col2, col3 = st.columns(3)
    with col1:
        a_str = st.text_input("Bok (a)", value="2")
    with col2:
        b_str = st.text_input("Bok (b)", value="sqrt(2)")
    with col3:
        kat_str = st.text_input("Kąt (w stopniach)", value="45")

    a = parse_input(a_str)
    b = parse_input(b_str)
    kat = parse_input(kat_str)

    if a and b and kat:
        # Zamiana stopni na radiany i wyliczenie dokładnego sinusa
        kat_rad = kat * sp.pi / 180
        sinus_kata = sp.simplify(sp.sin(kat_rad))

        pole = sp.simplify(sp.Rational(1, 2) * a * b * sinus_kata)

        st.info("Krok po kroku:")
        st.latex(f"\\sin({kat}^\\circ) = {sp.latex(sinus_kata)}")
        st.success("**Dokładne pole trójkąta:**")
        st.latex(f"P = {sp.latex(pole)}")
        st.caption(f"W przybliżeniu: {float(pole.evalf()):.4f}")

# --- METODA 3: Wzór Herona ---
elif metoda == "3. Trzy boki (Wzór Herona)":
    st.header("Metoda 3: Wzór Herona")
    col1, col2, col3 = st.columns(3)
    with col1:
        a_str = st.text_input("Bok (a)", value="4")
    with col2:
        b_str = st.text_input("Bok (b)", value="4")
    with col3:
        c_str = st.text_input("Bok (c)", value="4")

    a = parse_input(a_str)
    b = parse_input(b_str)
    c = parse_input(c_str)

    if a and b and c:
        if sprawdz_trojkat(a, b, c):
            p = (a + b + c) / 2
            pole = sp.simplify(sp.sqrt(p * (p - a) * (p - b) * (p - c)))

            st.success("**Dokładne pole trójkąta:**")
            st.latex(f"P = {sp.latex(pole)}")
            st.caption(f"W przybliżeniu: {float(pole.evalf()):.4f}")
        else:
            st.error("Z podanych boków nie da się zbudować trójkąta!")

# --- METODA 4: Twierdzenie Cosinusów ---
elif metoda == "4. Trzy boki (Twierdzenie cosinusów)":
    st.header("Metoda 4: Twierdzenie Cosinusów")
    col1, col2, col3 = st.columns(3)
    with col1:
        a_str = st.text_input("Bok (a)", value="2")
    with col2:
        b_str = st.text_input("Bok (b)", value="2")
    with col3:
        c_str = st.text_input("Bok (c)", value="2*sqrt(3)")

    a = parse_input(a_str)
    b = parse_input(b_str)
    c = parse_input(c_str)

    if a and b and c:
        if sprawdz_trojkat(a, b, c):
            # 1. Cosinus ze wzoru: c^2 = a^2 + b^2 - 2ab*cos(gamma)
            cos_gamma = sp.simplify((a ** 2 + b ** 2 - c ** 2) / (2 * a * b))

            # 2. Sinus ze wzoru z jedynki trygonometrycznej: sin = sqrt(1 - cos^2)
            sin_gamma = sp.simplify(sp.sqrt(1 - cos_gamma ** 2))

            # 3. Pole
            pole = sp.simplify(sp.Rational(1, 2) * a * b * sin_gamma)

            st.info("Krok po kroku:")
            st.latex(f"\\cos(\\gamma) = {sp.latex(cos_gamma)}")
            st.latex(f"\\sin(\\gamma) = {sp.latex(sin_gamma)}")

            st.success("**Dokładne pole trójkąta:**")
            st.latex(f"P = {sp.latex(pole)}")
            st.caption(f"W przybliżeniu: {float(pole.evalf()):.4f}")
        else:
            st.error("Z podanych boków nie da się zbudować trójkąta!")