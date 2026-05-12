import streamlit as st
from core.loader import load_csv
from core.cleaner import clean_text
from nlp.extractor import process_summary

st.set_page_config(
    page_title="Crime Intelligence",
    layout="wide"
)

st.title("Inteligencia Criminal 911")

file = st.file_uploader(
    "Subir CSV",
    type=["csv"]
)

if file:

    df = load_csv(file)

    st.success("CSV cargado")

    st.metric(
        "Total registros",
        len(df)
    )

    if "RESUMEN" in df.columns:
        df["RESUMEN_LIMPIO"] = df["RESUMEN"].apply(clean_text)

        results = df["RESUMEN"].apply(process_summary)

        df["victima_detectada"] = results.apply(lambda x: x["victima_detectada"])
        df["objetos_detectados"] = results.apply(lambda x: ",".join(x["objetos_detectados"]))
        df["violencia_detectada"] = results.apply(lambda x: x["violencia_detectada"])

        st.dataframe(df)