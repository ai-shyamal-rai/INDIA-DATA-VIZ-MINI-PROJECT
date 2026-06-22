# India Data Viz — Mini Project

An interactive Streamlit app for visualizing Indian census/demographic data on a district-level map — select a state, choose two parameters, and see them plotted as size and color on an interactive scatter map.

## ✨ Features

- **State Selection** — Choose a specific state or view "Overall India" for a nationwide map.
- **Primary & Secondary Parameter Selection** — Pick any two columns from the dataset (e.g., population, literacy rate) to visualize simultaneously.
- **Interactive Scatter Map** — Districts are plotted on a map where:
  - **Size** represents the primary parameter
  - **Color** represents the secondary parameter (using a Plasma color scale)
- **Hover Details** — Hover over any point to see the district name.
- **Wide Layout** — Page configured for a wide view so the map has maximum space.

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly Express (`scatter_mapbox`)
- **Dataset:** Indian Census/Demographic data (Kaggle) — `india.csv`
- **Package Management:** [uv](https://github.com/astral-sh/uv) (`pyproject.toml`) and/or `pip` (`requirements.txt`)

## 📁 Project Structure

```
india-data-viz-mini-project/
├── app.py                # Main Streamlit app — sidebar controls & map rendering
├── india.csv             # Census/demographic dataset (Kaggle)
├── pyproject.toml        # Project metadata and dependencies
├── requirements.txt      # Project dependencies (pip-based installs)
└── .gitignore
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- [uv](https://github.com/astral-sh/uv) installed (or use `pip` with `requirements.txt`)

### Installation

**Using uv:**
```bash
git clone https://github.com/ai-shyamal-rai/india-data-viz-mini-project.git
cd india-data-viz-mini-project
uv sync
```

**Using pip:**
```bash
git clone https://github.com/ai-shyamal-rai/india-data-viz-mini-project.git
cd india-data-viz-mini-project
pip install -r requirements.txt
```

### Running the App

**Using uv:**
```bash
uv run streamlit run app.py
```

**Using pip/venv:**
```bash
streamlit run app.py
```

The app will open automatically in your browser at: **`http://localhost:8501`**

## 📊 Usage

1. Launch the app.
2. In the sidebar, **select a state** (or keep "Overall India" selected for a nationwide view).
3. **Select a Primary Parameter** — this determines the size of each point on the map.
4. **Select a Secondary Parameter** — this determines the color of each point on the map.
5. Click **"Plot Graph"**.
6. Explore the interactive map — hover over any district to see its name, and zoom/pan as needed.

## 🗺️ Roadmap

- [ ] Migrate from `scatter_mapbox` to `scatter_map` (per Plotly's deprecation notice)
- [ ] Add a data table view alongside the map
- [ ] Add a search/filter option for specific districts
- [ ] Deploy to Streamlit Community Cloud

## 📄 License

This project is licensed under the MIT License — feel free to use and modify it.

## 🙋 Author

Built by [Shyamal Rai](https://github.com/ai-shyamal-rai).