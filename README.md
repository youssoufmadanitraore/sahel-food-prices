# Prix alimentaires au Sahel : Mali, Burkina Faso, Niger (2015-2026)

*[English version below](#english-version)*

Dashboard interactif pour explorer l'évolution des prix des denrées de base (riz, mil, maïs, sorgho, etc.) sur les marchés du Mali, du Burkina Faso et du Niger, de janvier 2015 à mars 2026.

![Aperçu du dashboard](docs/dashboard.png)
Dashboard en ligne : https://sahel-prix-alimentaires.streamlit.app/

## Ce que fait le projet

- Filtrer par **pays**, **type de prix** (détail, gros), **produit**, **unité** et **période**
- Afficher le prix en **FCFA (XOF)** ou en **dollar US**
- Suivre le **prix médian** dans le temps, pays par pays
- Comparer la **dispersion des prix** d'une année à l'autre
- Visualiser sur une **carte** le dernier prix connu de chaque marché

## Données

- **Source :** WFP (Programme alimentaire mondial), *Global Food Prices*, via [HDX](https://data.humdata.org) et [Kaggle](https://www.kaggle.com/datasets/abhishekgupta56447/global-food-prices-database-wfp)
- **Licence :** CC BY 3.0 IGO
- **Volume utilisé :** 150 885 relevés de prix, de janvier 2015 à mars 2026
- **Couverture :** Mali (133 marchés, 48 produits), Burkina Faso (65 marchés, 9 produits), Niger (68 marchés, 9 produits)
- Les trois pays utilisent le franc CFA (XOF), ce qui rend les prix directement comparables.

`preparer_donnees.py` fusionne les fichiers annuels du WFP et ne garde que ces trois pays, à partir de 2015. Il produit `prix_sahel_2015.csv`.

## Observations

Lectures faites sur le dashboard (valeurs approximatives, en FCFA par kg, prix de détail) :

- **Riz importé :** prix très stable de 2015 à 2021 (environ 360-400 au Mali et au Burkina, 450-480 au Niger), puis hausse dans les trois pays. Le Niger atteint un pic d'environ 750 vers mi-2024, puis redescend autour de 500 début 2026.
- **Mil :** hausse marquée en 2022-2023 (au-dessus de 400 au Mali et au Burkina), nouveau pic au Niger vers 2024 (environ 460), puis baisse vers 230-270 début 2026.
- **Carte :** les prix les plus élevés se trouvent sur des marchés du nord du Mali.

Ces observations décrivent les données. Elles ne démontrent pas de cause : la hausse des prix coïncide avec plusieurs facteurs possibles (conflits, climat, prix mondiaux, restrictions commerciales) qu'il faudrait étudier séparément.

## Limites

- Les prix sont **nominaux** (non corrigés de l'inflation).
- Le nombre de marchés relevés varie selon les mois et les pays, d'où l'usage de la **médiane**, moins sensible à ces variations que la moyenne.
- Le Burkina Faso et le Niger n'ont que 9 produits dans la base, contre 48 pour le Mali.
- Les unités varient selon les produits : le dashboard demande de choisir l'unité avant d'afficher les graphiques.

## Lancer le projet

```bash
git clone https://github.com/youssoufmadanitraore/sahel-food-prices.git
cd sahel-food-prices
pip install -r requirements.txt
streamlit run app.py
```

## Technologies

Python, pandas, Streamlit, Plotly.

## Structure

| Fichier | Rôle |
|---|---|
| `app.py` | Dashboard Streamlit |
| `preparer_donnees.py` | Préparation des données (filtre pays et période) |
| `prix_sahel_2015.csv` | Données préparées |
| `docs/dashboard.png` | Capture du dashboard |
| `requirements.txt` | Dépendances |

## Auteur

**Youssouf Madani Traoré**, étudiant en B3 IA & Data à l'ECE Paris.
GitHub : [youssoufmadanitraore](https://github.com/youssoufmadanitraore)

---

# English version

Interactive dashboard to explore staple food prices (rice, millet, maize, sorghum, etc.) in markets of Mali, Burkina Faso and Niger, from January 2015 to March 2026.

## Features

- Filter by country, price type (retail, wholesale), product, unit and period
- Show prices in CFA francs (XOF) or US dollars
- Track the median price over time, by country
- Compare price dispersion year by year
- Map the latest known price of each market

## Data

- **Source:** WFP (World Food Programme), *Global Food Prices*, via HDX and Kaggle
- **License:** CC BY 3.0 IGO
- **Size:** 150,885 price records, January 2015 to March 2026
- **Coverage:** Mali (133 markets, 48 products), Burkina Faso (65 markets, 9 products), Niger (68 markets, 9 products)

## Observations

Rough readings from the dashboard (CFA francs per kg, retail prices): imported rice was stable until 2021, then rose in all three countries, with Niger peaking at around 750 in mid-2024 before falling back to about 500 in early 2026. Millet shows a similar pattern, with a sharp rise in 2022-2023. The highest prices on the map are in northern Mali. These are descriptive observations, not proof of causes.

## Limitations

Prices are nominal (not adjusted for inflation). The number of markets reporting varies over time, which is why the median is used. Burkina Faso and Niger only have 9 products in the dataset.

## Run it

```bash
git clone https://github.com/youssoufmadanitraore/sahel-food-prices.git
cd sahel-food-prices
pip install -r requirements.txt
streamlit run app.py
```

## Author

**Youssouf Madani Traoré**, B3 AI & Data student at ECE Paris.
