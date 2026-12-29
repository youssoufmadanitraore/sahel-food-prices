import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Prix alimentaires au Sahel", layout="wide")

NOMS = {"MLI": "Mali", "BFA": "Burkina Faso", "NER": "Niger"}


@st.cache_data
def charger():
    df = pd.read_csv("prix_sahel_2015.csv", low_memory=False, parse_dates=["date"])
    df = df.drop_duplicates().dropna(subset=["price"])
    df = df[df["price"] > 0]
    df["pays"] = df["countryiso3"].map(NOMS)
    return df


df = charger()

st.title("Prix alimentaires au Sahel (Mali, Burkina Faso, Niger)")
st.caption("Source : WFP – Global Food Prices (HDX / Kaggle), licence CC BY 3.0 IGO. 2015 – mars 2026.")

# --- Filtres ---
st.sidebar.header("Filtres")
pays = st.sidebar.multiselect("Pays", list(NOMS.values()), default=list(NOMS.values()))
types = sorted(df["pricetype"].dropna().unique())
type_prix = st.sidebar.selectbox("Type de prix", types, index=types.index("Retail") if "Retail" in types else 0)

d = df[df["pays"].isin(pays) & (df["pricetype"] == type_prix)]
if d.empty:
    st.warning("Aucune donnée pour ces filtres.")
    st.stop()

produits = d["commodity"].value_counts().index.tolist()
produit = st.sidebar.selectbox("Produit", produits)
d = d[d["commodity"] == produit]

unites = d["unit"].value_counts().index.tolist()
unite = st.sidebar.selectbox("Unité", unites)
d = d[d["unit"] == unite]

monnaie = st.sidebar.radio("Prix en", ["FCFA (XOF)", "Dollar US"])
col = "price" if monnaie.startswith("FCFA") else "usdprice"

dmin, dmax = d["date"].min().to_pydatetime(), d["date"].max().to_pydatetime()
if dmin == dmax:
    st.warning("Une seule date disponible pour ce produit.")
    st.stop()
debut, fin = st.sidebar.slider("Période", dmin, dmax, (dmin, dmax), format="MM/YYYY")
d = d[(d["date"] >= debut) & (d["date"] <= fin)]
if d.empty:
    st.warning("Aucune donnée sur cette période.")
    st.stop()

# --- Indicateurs (médiane : moins sensible aux marchés qui apparaissent ou disparaissent) ---
serie = d.groupby(pd.Grouper(key="date", freq="MS"))[col].median().dropna()
c1, c2, c3, c4 = st.columns(4)
dernier_prix = serie.iloc[-1]
c1.metric("Dernier prix médian",
          f"{dernier_prix:,.0f}".replace(",", " ") if col == "price" else f"{dernier_prix:.2f}")
ancien = serie[serie.index <= serie.index[-1] - pd.DateOffset(years=1)]
if len(ancien):
    c2.metric("Variation sur 12 mois", f"{(dernier_prix / ancien.iloc[-1] - 1) * 100:+.1f} %")
else:
    c2.metric("Variation sur 12 mois", "n/d")
c3.metric("Marchés", d["market"].nunique())
c4.metric("Observations", f"{len(d):,}".replace(",", " "))

# --- Évolution dans le temps ---
mensuel = d.groupby([pd.Grouper(key="date", freq="MS"), "pays"])[col].median().reset_index()
fig = px.line(mensuel, x="date", y=col, color="pays",
              title=f"Évolution du prix médian : {produit} ({unite})",
              labels={"date": "", col: monnaie, "pays": "Pays"})
st.plotly_chart(fig, use_container_width=True)

g1, g2 = st.columns(2)

# --- Distribution par année ---
d = d.assign(annee=d["date"].dt.year)
fig2 = px.box(d, x="annee", y=col, color="pays",
              title="Dispersion des prix par année",
              labels={"annee": "Année", col: monnaie, "pays": "Pays"})
g1.plotly_chart(fig2, use_container_width=True)

# --- Carte des marchés ---
dernier = (d.sort_values("date").groupby("market").tail(1)
           .dropna(subset=["latitude", "longitude"]))
centre = dict(lat=14, lon=-2)
fonction_carte = getattr(px, "scatter_map", None)
if fonction_carte:
    fig3 = fonction_carte(dernier, lat="latitude", lon="longitude", color=col,
                          hover_name="market", hover_data=["pays", "date"],
                          zoom=4.2, center=centre,
                          title="Dernier prix connu par marché",
                          color_continuous_scale="YlOrRd")
else:
    fig3 = px.scatter_mapbox(dernier, lat="latitude", lon="longitude", color=col,
                             hover_name="market", zoom=4.2, center=centre,
                             mapbox_style="open-street-map",
                             title="Dernier prix connu par marché",
                             color_continuous_scale="YlOrRd")
g2.plotly_chart(fig3, use_container_width=True)

with st.expander("Voir les données"):
    st.dataframe(d.drop(columns=["annee"]).sort_values("date", ascending=False))