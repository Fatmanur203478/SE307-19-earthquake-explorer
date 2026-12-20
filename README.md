# 🌍 Earthquake Catalogue Explorer

**SE307 – Programming with Python | Term Project**  
**Topic Code:** `SE307-19`  
**Team:** 5 students  
**Repository:** [SE307-19-earthquake-explorer](https://github.com/Fatmanur203478/SE307-19-earthquake-explorer)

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
| **Sehle Beyza Pişkinleblebici** | 230201046 | [SehleBeyza](https://github.com/SehleBeyza) | Loading and preparing earthquake data, maintaining the local earthquake dataset, and CSV export | `data_loader.py`, `export.py`, `data/earthquakes.csv` |
| **Melike Sena Yiğit** | 230201080 | [melikesenayigit](https://github.com/melikesenayigit) | Interactive earthquake location and timeline maps, visual assets, installation checks, and presentation preparation. | `map_view.py`, `background/earth.jpg` |
| **Ecenur Kozkıran** | 230201053 | [Ecenur29](https://github.com/Ecenur29) | Developing the command-line script for checking data loading, filters, statistics, and CSV export, managing dependencies, and helping with setup and testing. | `app.py`, `requirements.txt` |

## What We Did

- **Fatma Nur:** Developed statistical charts, earthquake magnitude categories, Top 10 rankings, period and regional comparisons, selected-event analysis, PNG export functionality, dashboard features, documentation, testing, and team coordination.
- **Rümeysa:** Developed the main dashboard, filtering system, USGS API data retrieval and live refresh, duplicate prevention and backups, density and depth maps, active fault-line visualization, Turkey province-based geographical matching, dashboard navigation, and overall integration.
- **Sehle:** Worked on earthquake dataset preparation, data loading, maintenance, and CSV export.
- **Melike Sena:** Developed location and timeline maps, worked on visual assets and application setup, and prepared the project presentation.
- **Ecenur:** Worked on a command-line script to check data loading, filters, statistics, and CSV export. She also helped with the required packages, application setup, and testing.

## Main Features

Our dashboard includes the following features:

- **Interactive filters:** Filter earthquake records by country, region, magnitude, depth, and date.
- **Summary statistics:** Display total records, selected data percentage, average and maximum magnitude, and average depth.
- **Six interactive charts:**
  1. Magnitude Distribution
  2. Depth Distribution
  3. Magnitude vs Depth
  4. Daily Earthquake Activity
  5. Monthly Earthquake Activity
  6. Magnitude Category Analysis
- **Global earthquake maps:** Explore earthquake locations, geographical density, depth distribution, and earthquake activity over time through four map views.
- **Active fault lines:** Display an optional fault-line layer on the earthquake maps.
- **Top 10 Largest Earthquakes:** Examine the largest events in the selected dataset.
- **Latest Earthquakes:** View the most recent records matching the active filters.
- **Selected Event Analysis:** Select up to three earthquakes and examine their details through individual analysis cards.
- **Period Comparison:** Compare earthquake activity across two selected date ranges.
- **Regional Comparison:** Compare earthquake statistics between two selected countries.
- **CSV export:** Download filtered earthquake records.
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
├── requirements.txt
├── README.md
└── .gitignore
```

### Main Modules

- `dashboard.py`: The main Streamlit application file. It brings together the filters, statistics, charts, maps, and other dashboard features.
- `app.py`: A separate command-line script we use to check data loading, filtering, basic statistics, and CSV export.
- `data_loader.py`: Loads, retrieves, merges, and updates earthquake records.
- `filters.py`: Handles magnitude, depth, date, country, and region filters.
- `location_parser.py`: Extracts geographical information from earthquake location descriptions.
- `earthquake_stats.py`: Calculates earthquake statistics.
- `charts.py`: Creates the interactive charts.
- `map_view.py`: Creates the global earthquake, density, depth, and timeline maps.
- `fault_lines.py`: Loads and displays active fault lines.
- `comparison.py`: Handles period and regional comparison calculations.
- `event_analysis.py`: Creates detailed analysis cards for selected earthquakes.
- `geospatial.py`: Matches earthquake records with Turkish provinces using GeoJSON boundaries.
- `export.py`: Handles CSV exports.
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

We tested our project on both **macOS and Windows** using Python, VS Code, and Streamlit. We wanted to make sure the application worked properly on different operating systems and that the main features worked as expected.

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
| CSV Export | Selected earthquake records should be exported to a readable CSV file. | We exported earthquake records and confirmed that the CSV file could be opened and read correctly. | Passed |

### Issues We Fixed During Development

While testing the project, we also found and fixed a few problems:

- **Magnitude Distribution:** We fixed the duplicated magnitude histogram and checked that the graph was displayed correctly.
- **Charts and Statistics:** We improved the existing charts and made sure the statistics were updated based on the selected filters.
- **Map Display:** We adjusted the layout and size of the maps to make them easier to view.
- **Comparisons:** We tested the period and country comparison features with different selections.
- **PNG Export:** We checked that downloaded charts were readable and suitable for use in our report and presentation.

We mainly tested the application manually through the Streamlit interface. We also used Python function checks to verify some calculations and data processing steps. We did not create a separate automated test suite.

Overall, our tests on both macOS and Windows showed that the main features of the Earthquake Catalogue Explorer worked as expected.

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
