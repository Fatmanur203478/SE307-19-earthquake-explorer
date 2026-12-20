# 🌍 Earthquake Catalogue Explorer

**Üsküdar University | SE307 – Programming with Python | Term Project**  
**Instructor:** Selma Güzel  
**Topic Code:** `SE307-19`  
**Team:** 5 students  
**Repository:** [SE307-19-earthquake-explorer](https://github.com/Fatmanur203478/SE307-19-earthquake-explorer)

## 📘 Project Report (Google Colab Notebook) & 🎥 Presentation Video

> Per course requirements, our project report consists of this GitHub `README.md` and our executable **Google Colab Project Report Notebook**.

- **Colab Report Notebook:** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Fatmanur203478/SE307-19-earthquake-explorer/blob/main/SE307_19_Earthquake_Explorer_Report.ipynb)  
  File in repository: [`SE307_19_Earthquake_Explorer_Report.ipynb`](SE307_19_Earthquake_Explorer_Report.ipynb) — covers full project architecture, data quality diagnostics, filtering, all charts & maps (including active fault lines and Turkey province choropleth), period & country comparisons, exports, and live `pytest` verification.
- **English Presentation Video (Google Drive):** `[TODO: Add Google Drive Video Link Here — set access to "Anyone with the link" or share with selma.guzel@uskudar.edu.tr]`  
  *(Each team member presents their own code modules and contributions in English directly over the project code.)*

## About the Project

**Earthquake Catalogue Explorer** is a Python-based interactive dashboard for exploring historical earthquake records from the USGS Earthquake Catalog.

Our application allows us to filter earthquake records, examine geographical distributions, analyze earthquake statistics, and visualize patterns through interactive charts and maps.

The project focuses on historical data analysis and visualization. It does not predict future earthquakes or provide emergency warnings.

## Team Contributions

We work together to develop, integrate, and test the application. The table below summarizes our main responsibilities and the project files associated with each contribution.

| Team member | Student number | GitHub | Main responsibilities | Files |
|---|---|---|---|---|
| **Fatma Nur Fidan (Team Leader)** | 230201055 | [Fatmanur203478](https://github.com/Fatmanur203478) | Fixing and improving the six charts, filter-based statistics, magnitude categories, Top 10 analysis, date-range and country comparisons, selected-event analysis, PNG exports, dashboard integration, testing, documentation, and team coordination | `charts.py`, `earthquake_stats.py`, `comparison.py`, `dashboard.py`, `event_analysis.py`, `map_view.py`, `README.md`, `.gitignore` |
| **Rümeysa Savaş** | 240201009 | [rumeysassvas](https://github.com/rumeysassvas) | Dashboard development and integration, earthquake filters, country and region parsing, USGS API integration and live data refresh, duplicate prevention and backups, density and depth map development, active fault-line integration, Turkey province-based geographical matching, dashboard navigation, and testing | `dashboard.py`, `filters.py`, `location_parser.py`, `data_loader.py`, `fault_lines.py`, `map_view.py`, `geospatial.py`, `data/active_faults.geojson`, `data/turkey_provinces.geojson` |
| **Sehle Beyza Pişkinleblebici** | 230201046 | [SehleBeyza](https://github.com/SehleBeyza) | Loading and preparing earthquake data, maintaining the local earthquake dataset, custom CSV upload and schema validation, dataset quality overview, enhanced CSV/JSON exports and Markdown summary reports, depth category and Turkey province analytics/choropleth map, keyword search and filter UX improvements, automated `pytest` unit testing, and compiling the Google Colab project report notebook | `data_loader.py`, `export.py`, `filters.py`, `earthquake_stats.py`, `charts.py`, `map_view.py`, `geospatial.py`, `dashboard.py`, `tests/`, `SE307_19_Earthquake_Explorer_Report.ipynb`, `data/earthquakes.csv`, `README.md` |
| **Melike Sena Yiğit** | 230201080 | [melikesenayigit](https://github.com/melikesenayigit) | Interactive earthquake map with magnitude-based marker sizes and colors, visual assets and the app banner image, animated timeline map with monthly and yearly frames showing how earthquake activity accumulated over the selected period, fault-line legend readability improvements, fresh Windows installation with setup documentation, and cross-platform testing of the main dashboard features (filters, period and regional comparisons, CSV and PNG exports, and empty-result behavior) | `map_view.py`, `background/earth.jpg`, `README.md` (Windows testing and setup section) |
| **Ecenur Kozkıran** | 230201053 | [Ecenur29](https://github.com/Ecenur29) | Developing the command-line script for checking data loading, filters, statistics, and CSV export, managing dependencies, and helping with setup and testing. | `app.py`, `requirements.txt` |

## What We Did

- **Fatma Nur:** Developed statistical charts, earthquake magnitude categories, Top 10 rankings, period and regional comparisons, selected-event analysis, PNG export functionality, dashboard features, documentation, testing, and team coordination.
- **Rümeysa:** Developed the main dashboard, filtering system, USGS API data retrieval and live refresh, duplicate prevention and backups, density and depth maps, active fault-line visualization, Turkey province-based geographical matching, dashboard navigation, and overall integration.
- **Sehle:** Worked on earthquake dataset preparation, data loading, maintenance, custom CSV upload/validation, dataset quality overview, enhanced CSV/JSON and summary report exports, depth category and Turkey province analysis (Top 10 chart & choropleth map), keyword search and filter UX improvements, bug fixes, automated `pytest` unit tests, and the full Google Colab project report notebook (`SE307_19_Earthquake_Explorer_Report.ipynb`).
- **Melike Sena:** Developed location and timeline maps, worked on visual assets and application setup, and prepared the project presentation.
- **Ecenur:** Worked on a command-line script to check data loading, filters, statistics, and CSV export. She also helped with the required packages, application setup, and testing.

## Main Features

Our dashboard includes the following features:

- **Interactive filters:** Filter earthquake records by location keyword, country, region, Turkish province, magnitude range (min–max), depth, and date — with an active filter summary bar and one-click Reset Filters button.
- **Summary statistics:** Display total records, selected data percentage, average and maximum magnitude, and average depth.
- **Seven interactive charts:**
  1. Magnitude Distribution
  2. Depth Distribution
  3. Magnitude Category Analysis
  4. Depth Category Analysis (Shallow, Intermediate, Deep)
  5. Magnitude vs Depth
  6. Daily Earthquake Activity
  7. Monthly Earthquake Activity
- **Global earthquake maps:** Explore earthquake locations, geographical density, depth distribution, and earthquake activity over time through four map views.
- **Turkey Province Analysis:** View the Top 10 most active Turkish provinces, an interactive Turkey province choropleth map, and a downloadable province statistics table powered by `data/turkey_provinces.geojson`.
- **Active fault lines:** Display an optional fault-line layer on the earthquake maps.
- **Top 10 Largest Earthquakes:** Examine the largest events in the selected dataset.
- **Latest Earthquakes:** View the most recent records matching the active filters.
- **Selected Event Analysis:** Select up to three earthquakes and examine their details through individual analysis cards.
- **Period Comparison:** Compare earthquake activity across two selected date ranges.
- **Regional Comparison:** Compare earthquake statistics between two selected countries.
- **Enhanced exports & summary reports:** Export filtered data as column-selectable CSV or JSON (automatically excluding internal map geometry) and generate a downloadable Markdown analysis report.
- **Custom CSV upload:** Upload and validate external USGS-style CSV files to explore them with the same dashboard controls.
- **Dataset & Data Quality Overview:** Inspect archive time coverage, duplicate-ID checks, missing-value percentages by column, and local backup files.
- **PNG export:** Save supported charts and maps as images.
- **Live data refresh:** Retrieve newer earthquake records directly from the USGS API.
- **Duplicate prevention and backups:** Merge records using unique earthquake IDs and create a backup before updating the local archive.

Most sections of our dashboard use the selected filters, including country, region, province (for Türkiye), magnitude, depth, and date. This allows us to explore the earthquake data and see how the charts, statistics, maps, and results change based on our selections.

For **Period Comparison**, we use the selected location, magnitude, and depth filters, but choose two separate date ranges for comparison. This makes it possible to compare earthquake activity between different periods without being limited by the main date filter.

For **Regional Comparison**, we use the full earthquake dataset instead of the main dashboard filters. This allows us to select two countries and compare their earthquake statistics independently.

## Tools and Libraries

| Tool | Purpose |
|---|---|
| **Python 3.12** | Main programming language |
| **Streamlit** | Dashboard interface and interactive controls |
| **Pandas** | Data loading, filtering, and processing |
| **NumPy** | Numerical operations |
| **GeoPandas** | Geographical processing and province matching |
| **Plotly** | Interactive charts and maps |
| **Requests** | Communication with the USGS API |
| **JSON / GeoJSON** | Reading and storing geographical data |
| **GitHub** | Version control and team collaboration |
| **VS Code** | Development and local testing |

Required Python packages are listed in `requirements.txt`.

## Project Structure

```text
SE307-19-earthquake-explorer/
├── .streamlit/
│   └── config.toml
├── background/
│   └── earth.jpg
├── data/
│   ├── earthquakes.csv
│   ├── active_faults.geojson
│   └── turkey_provinces.geojson
├── app.py
├── dashboard.py
├── data_loader.py
├── filters.py
├── location_parser.py
├── earthquake_stats.py
├── charts.py
├── map_view.py
├── fault_lines.py
├── comparison.py
├── event_analysis.py
├── geospatial.py
├── export.py
├── tests/
│   ├── conftest.py
│   ├── test_comparison.py
│   ├── test_data_loader.py
│   ├── test_earthquake_stats.py
│   ├── test_export.py
│   ├── test_filters.py
│   └── test_location_parser.py
├── SE307_19_Earthquake_Explorer_Report.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

### Main Modules

- `dashboard.py`: The main Streamlit application file. It brings together the filters, statistics, charts, maps, exports, and data quality features.
- `app.py`: A separate command-line script used to check data loading, filtering, basic statistics, and CSV export.
- `data_loader.py`: Loads, retrieves (USGS API), merges, backs up, validates uploaded CSVs, and computes dataset quality reports.
- `filters.py`: Handles magnitude range, depth, date, country, region, Turkish province, and keyword filters.
- `location_parser.py`: Extracts normalized country and region fields from USGS location descriptions.
- `earthquake_stats.py`: Calculates summary KPIs, magnitude/depth categories, Top 10 rankings, and Turkey province summaries.
- `charts.py`: Creates the seven analytical Plotly charts and Turkey Top 10 province bar chart.
- `map_view.py`: Creates the global location, density, depth, animated timeline, and Turkey province choropleth maps.
- `fault_lines.py`: Loads and displays active fault lines from the GEM GeoJSON layer.
- `comparison.py`: Handles period-vs-period and country-vs-country comparison calculations.
- `event_analysis.py`: Creates detailed inspection cards for selected earthquakes.
- `geospatial.py`: Matches earthquake records with Turkish provinces using GeoJSON boundaries.
- `export.py`: Handles column-selectable CSV and JSON exports and generates Markdown analysis reports.
- `tests/`: Automated `pytest` unit test suite (34 tests) covering filtering, statistics, data loading/validation, location parsing, comparisons, and exports.
- `SE307_19_Earthquake_Explorer_Report.ipynb`: Executable Google Colab project report covering the entire project architecture, analysis, visualizations, and tests.
- `data/earthquakes.csv`: Stores the local earthquake catalogue.
- `data/active_faults.geojson`: Stores geographical active fault-line data.
- `data/turkey_provinces.geojson`: Stores Turkish province boundaries.

## Installation and Setup

We use **Python 3.12** for development.

### 1. Clone the repository

```bash
git clone https://github.com/Fatmanur203478/SE307-19-earthquake-explorer.git
cd SE307-19-earthquake-explorer
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run dashboard.py
```

The dashboard opens in a browser, usually at `http://localhost:8501`.

## Data Sources

### Earthquake Data

We use historical earthquake records from the **USGS Earthquake Catalog**.

- [USGS Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/)
- [USGS FDSN Event Web Service](https://earthquake.usgs.gov/fdsnws/event/1/)

### Dataset Information

Our project uses earthquake records from the USGS Earthquake Catalog. The local dataset is stored in `data/earthquakes.csv`.

At the time of our latest dataset update, the CSV file contained **24,417 earthquake records**, covering the period from **March 30, 2026, to December 12, 2026 (UTC)**.

This dataset is a saved snapshot of earthquake records, not a continuously updated live feed. When we use the data refresh feature, the application checks the latest timestamp in the local archive, retrieves newer records from the USGS API, and merges them using unique earthquake IDs.

Before updating the local CSV archive, the application creates a timestamped backup. After a refresh, the number of records and the available date range may change. These updates are saved locally and do not automatically update the GitHub repository.

### Active Fault-Line Data

We use the **GEM Global Active Faults Database** for the active fault-line visualization.

- [GEM Global Active Faults Database](https://github.com/GEMScienceTools/gem-global-active-faults)

The fault-line data is stored in `data/active_faults.geojson` and displayed as an optional map layer.

**Dataset reference:**

Styron, R., & Pagani, M. (2020). The GEM Global Active Faults Database. *Earthquake Spectra, 36*(1_suppl), 160–180. https://doi.org/10.1177/8755293020944182

The dataset is licensed under **CC BY-SA 4.0**.

## Testing

### Automated Unit Tests (`pytest`)

The `tests/` directory includes an automated `pytest` suite (**34 unit tests** across 6 test files) covering filters, statistics, depth and Turkey province aggregations, location parsing, period/country comparisons, GeoJSON/CSV data loading and validation, and CSV/JSON/Markdown exports.

To run the test suite:

```bash
python -m pip install pytest
python -m pytest -v
```

### Manual & Cross-Platform Testing

We also tested our project manually on both **macOS and Windows** using Python 3.12, VS Code, and Streamlit to ensure the application works reliably across operating systems and that all interactive features behave as expected.

During development, we tested the filters, statistics, charts, comparison features, maps, and data export options. We also checked whether the earthquake data was processed correctly and whether the different parts of the dashboard worked together.

The table below summarizes our main tests and their results.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Dashboard Startup | The application should open in a browser without errors that prevent it from running. | We successfully launched the Streamlit dashboard at localhost:8501. | Passed |
| Filtering and Statistics | Changing magnitude, depth, and date filters should update the earthquake records and statistics. | We applied different filters and confirmed that the displayed records and statistics changed accordingly. | Passed |
| Magnitude Categories and Top 10 | Earthquakes should be grouped into the correct magnitude categories, and the Top 10 table should display the ten largest events. | We checked that the category totals matched the valid earthquake records and that the Top 10 table displayed ten events. | Passed |
| Period Comparison | Two selected date ranges should display separate earthquake statistics. | We compared different months and confirmed that the application calculated and displayed separate statistics for each period. | Passed |
| Country Comparison | Two selected countries should show their own earthquake statistics. | We compared Japan and Türkiye and checked that the results were displayed separately. | Passed |
| Selected Event Analysis | Selecting earthquake records should open detailed analysis cards. | We selected two earthquakes and checked their magnitude, depth, location, and comparison information. | Passed |
| PNG Export | Charts should be downloadable as readable PNG images. | We downloaded the Magnitude Distribution chart and opened the file to check the graph, values, and axis labels. | Passed |
| Timeline Map Animation | The animation should move through the available dates and update earthquake locations. | We played the animation and confirmed that the earthquake markers changed as the timeline moved forward. | Passed |
| Active Fault Lines | Enabling the fault-line option should display the fault lines together with the earthquake map. | We enabled the fault-line option and confirmed that the fault lines were displayed on the map. | Passed |
| USGS Data Refresh and Backup | The application should retrieve updated earthquake records, avoid duplicate event IDs, and create a backup of the existing CSV file. | We tested the refresh process and confirmed that the data was updated and the backup functionality worked. | Passed |
| Windows Compatibility | The application should run on Windows without errors that prevent normal use. | We installed and ran the application on Windows and checked that the main dashboard features worked correctly. | Passed |
| macOS Compatibility | The application should run on macOS with the required Python packages installed. | We installed and ran the application on macOS using Python 3.12 and tested the main features successfully. | Passed |
| CSV / JSON / Report Export | Selected earthquake records and summary reports should export cleanly without internal geometry columns. | Verified column-selectable CSV/JSON exports and Markdown summary report generation. | Passed |
| Automated Unit Tests (`pytest`) | All 34 unit tests across core modules and edge cases should pass. | Ran `python -m pytest -v` and confirmed 34/34 tests passed. | Passed |

### Issues We Fixed During Development

While testing the project, we also found and fixed a few problems:

- **Magnitude Distribution:** We fixed the duplicated magnitude histogram and checked that the graph was displayed correctly.
- **Charts and Statistics:** We improved the existing charts and made sure the statistics were updated based on the selected filters.
- **Map Display:** We adjusted the layout and size of the maps to make them easier to view.
- **Comparisons:** We fixed the Period Comparison `st.expander` indentation so the controls properly collapse inside the expander, and tested period and country comparisons with different selections.
- **Exports & Data Validation:** We stripped the internal GeoDataFrame `geometry` column from exports and handled empty USGS GeoJSON responses safely in `data_loader.py` without raising a `KeyError`.
- **PNG Export:** We checked that downloaded charts were readable and suitable for use in our report and presentation.

Overall, both our automated `pytest` suite and our manual tests on macOS and Windows confirmed that all core features of the Earthquake Catalogue Explorer work as expected.

## Current Limitations

- The application analyzes historical earthquake records and does not predict future events.
- Results depend on the coverage and completeness of the available USGS data.
- The Locations, Depth, and Timeline maps display up to 1,500 earthquake markers to maintain responsiveness.
- The Density Map groups records geographically instead of displaying each earthquake individually.
- Active fault-line visualizations depend on the coverage and accuracy of the GEM dataset.
- Live data refresh updates the local CSV archive only.
- The application is intended for educational data analysis and visualization, not emergency warnings.

## Collaboration

We use a shared GitHub repository to manage our work. Team members develop features, commit changes, and use branches and pull requests to integrate updates into the main project.

We organize the application into separate modules to make development, testing, and maintenance easier.

## Sources and Development Support

- **Earthquake data:** USGS Earthquake Catalog and FDSN Event Web Service.
- **Fault-line data:** GEM Global Active Faults Database.
- **Python libraries:** Streamlit, Pandas, NumPy, GeoPandas, Plotly, and Requests.
- **Development tools:** VS Code and GitHub.
- **AI assistance:** We used ChatGPT as a support tool for planning, coding discussions, debugging, and documentation. We reviewed, integrated, and tested the changes within our project.

---

*Earthquake Catalogue Explorer is a group project developed to make historical earthquake data easier to explore through Python.*
