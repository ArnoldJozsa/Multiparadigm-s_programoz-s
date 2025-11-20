import streamlit as st
import requests
import pandas as pd
import altair as alt
from datetime import datetime

# ---------------------------------------------------------
# CONFIG
# ---------------------------------------------------------

API_BASE = "http://localhost:8000"   # ← később módosítható Render.com URL-re

st.set_page_config(page_title="Beadandó Mikroszerviz", layout="wide")


# ---------------------------------------------------------
# HELPER FÜGGVÉNYEK  (funkcionális programozás)
# ---------------------------------------------------------

def fetch(endpoint: str):
    """Egyszerű wrapper a GET API-hívásokhoz."""
    try:
        response = requests.get(f"{API_BASE}{endpoint}", timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Hiba történt: {e}")
        return None


def post(endpoint: str, payload: dict):
    """Wrapper a POST API-hívásokhoz."""
    try:
        response = requests.post(f"{API_BASE}{endpoint}", json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Hiba történt: {e}")
        return None


# ---------------------------------------------------------
# OLDAL CÍM
# ---------------------------------------------------------

st.title("📊 Mikroszerviz Beadandó – Streamlit Frontend")
st.write("FastAPI backend → Streamlit vizualizáció")


# ---------------------------------------------------------
# NAVIGÁCIÓ
# ---------------------------------------------------------

menu = st.sidebar.radio(
    "Navigáció",
    ["Adatok listázása", "Új adat felvétele", "Statisztika", "Automatizált adatok"]
)


# ---------------------------------------------------------
# 1) LISTÁZÁS NÉZET
# ---------------------------------------------------------

if menu == "Adatok listázása":
    st.header("📋 Adatok listázása")

    data = fetch("/items")

    if data:
        df = pd.DataFrame(data)
        st.dataframe(df)

        # Részletek lekérése
        item_id = st.number_input("Adj meg egy ID-t a részletekhez", min_value=1, step=1)

        if st.button("Részletek lekérése"):
            details = fetch(f"/items/{item_id}")
            if details:
                st.json(details)


# ---------------------------------------------------------
# 2) ADAT LÉTREHOZÁS
# ---------------------------------------------------------

elif menu == "Új adat felvétele":
    st.header("➕ Új adat hozzáadása")

    name = st.text_input("Név")
    value = st.number_input("Érték", step=1)

    if st.button("Mentés"):
        payload = {"name": name, "value": value}
        result = post("/items", payload)

        if result:
            st.success("Sikeres mentés!")
            st.json(result)


# ---------------------------------------------------------
# 3) STATISZTIKA & DIAGRAM
# ---------------------------------------------------------

elif menu == "Statisztika":
    st.header("📈 Statisztika és vizualizáció")

    stats = fetch("/stats")

    if stats:
        st.subheader("Backend-ből kapott statisztika")
        st.json(stats)

        df = pd.DataFrame(stats["data"])

        chart = (
            alt.Chart(df)
            .mark_bar()
            .encode(
                x="name:N",
                y="value:Q",
            )
        )

        st.altair_chart(chart, use_container_width=True)


# ---------------------------------------------------------
# 4) AUTOMATIZÁLT FELADAT / WEB SCRAPING
# ---------------------------------------------------------

elif menu == "Automatizált adatok":
    st.header("⏱ Automatizált háttérfolyamat eredményei")

    task_data = fetch("/auto/latest")

    if task_data:
        st.write("Utolsó automatikus futás:")
        st.json(task_data)


st.write("---")
st.caption("Streamlit frontend • Mikroszerviz beadandó · © 2025")
