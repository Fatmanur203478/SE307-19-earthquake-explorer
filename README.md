# 🌍 Earthquake Catalogue Explorer

**SE307 – Programming with Python | Term Project**  
**Topic Code:** `SE307-19`  
**Team:** 5 students  
**Repository:** [SE307-19-earthquake-explorer](https://github.com/Fatmanur203478/SE307-19-earthquake-explorer)

## About Our Project

We are building **Earthquake Catalogue Explorer**, a Python-based dashboard that helps us explore historical earthquake records from the USGS Earthquake Catalog. Instead of looking through thousands of rows in a spreadsheet, we can filter the data, view earthquake locations on a world map, and understand the results through charts and statistics.

Our goal is to make earthquake data easier to explore and compare. The application is designed for **data analysis and visualization**, not for predicting future earthquakes or issuing emergency warnings.

The dashboard includes interactive filters, summary statistics, charts, multiple world map visualizations, active fault-line overlays, CSV exports, and a live data refresh feature. We have also expanded the geographical coverage of the map and added different ways to examine earthquake locations, density, and depth.

## Our Team

We are a five-person team, and each of us is responsible for a different part of the Python application. We also work together on integration, testing, and the final report.

| Team member | Student number | GitHub | Main responsibilities | Files |
| --- | --- | --- | --- | --- |
| **Fatma Nur Fidan (Team Leader)** | 230201055 | [Fatmanur203478](https://github.com/Fatmanur203478) | Charts, statistics, README, `.gitignore`, period and regional comparisons and team coordination | `charts.py`, `earthquake_stats.py`, `README.md`, `.gitignore`, `comparison.py` |
| **Rümeysa Savaş** | 240201009 | [rumeysassvas](https://github.com/rumeysassvas) | Dashboard development, earthquake filtering, live data integration, active fault-line integration, map improvements, and geographical analysis | `dashboard.py`, `filters.py`, `location_parser.py`, `data_loader.py`, `fault_lines.py`, `geospatial.py`, `data/active_faults.geojson`, `data/turkey_provinces.geojson` |
| **Sehle Beyza Pişkinleblebici** | 230201046 | [SehleBeyza](https://github.com/SehleBeyza) | Loading and preparing earthquake data, and CSV export | `data_loader.py`, `export.py`, `data/earthquakes.csv` |
| **Melike Sena Yiğit** | 230201080 | [melikesenayigit](https://github.com/melikesenayigit) | Interactive earthquake map and visual assets | `map_view.py`, `background/earth.jpg` |
| **Ecenur Kozkıran** | 230201053 | [Ecenur29](https://github.com/Ecenur29) | Application entry point, dependencies, setup checks, and testing | `app.py`, `requirements.txt`, test work |

These are our agreed responsibilities. We will describe our final contributions based on the work we actually complete and our GitHub commit history.

## What Our Application Does

Our current dashboard brings together the following features:

- **Earthquake filters:** We can narrow down records by country, region, magnitude, depth, and date.
- **Summary statistics:** We display the total number of matching records, selected data percentage, average magnitude, maximum magnitude, and average depth.
- **Magnitude information:** Additional magnitude statistics, including the number of earthquakes with magnitudes of 5.0, 6.0, and 7.0 or higher, are available through interactive information tooltips.
- **Six charts:**
  1. Magnitude Distribution
  2. Depth Distribution
  3. Magnitude vs Depth
  4. Daily Earthquake Activity
  5. Monthly Earthquake Activity
  6. Magnitude Category Analysis
- **Locations Map:** Displays earthquake locations around the world. Marker sizes and colors represent earthquake magnitudes. The geographical coverage has been expanded with additional earthquake locations.
- **Density Map:** Groups earthquake records into geographical cells and uses color intensity to show where earthquakes are concentrated.
- **Depth Map:** Uses a color scale to represent earthquake depths and helps compare shallow and deep earthquakes across geographical areas.
- **Active fault lines:** We can optionally display active fault lines on the map as a separate red-line layer.
- **Map layer control:** The active fault-line layer can be enabled or disabled using the **Show Active Fault Lines** checkbox. It works with all three map modes.
- **Recent records:** We can view the 10 most recent earthquakes in the selected data.
- **Largest earthquakes:** We can examine the 10 largest earthquakes in the selected data.
- **CSV download:** We can export the filtered records for further analysis.
- **Period Comparison:** Allows us to compare earthquake activity across two selected date ranges.
- **Regional Comparison:** Allows us to examine and compare earthquake activity across geographical regions.
- **Live data refresh:** We can fetch the latest earthquake records from the USGS API and update our local CSV archive while keeping existing records.
- **Duplicate prevention:** New and existing earthquake records are merged using their unique IDs to prevent duplicate entries.
- **Data backup:** A backup of the existing CSV archive is created before a successful update.

The dashboard uses the same filtered dataset for its statistics, charts, map, tables, and CSV exports. This keeps the displayed results consistent when filters are changed.

## Tools and Libraries

| Tool | How we use it |
| --- | --- |
| **Python** | Main programming language |
| **Streamlit** | Dashboard interface and filters |
| **Pandas** | Reading, filtering, and preparing data |
| **NumPy** | Numerical operations where needed |
| **GeoPandas** | Processing geographical data and matching earthquake records to Turkish provinces |
| **Plotly** | Interactive charts and earthquake maps |
| **Requests** | Sending requests to the USGS API |
| **JSON** | Reading and processing geographical data in GeoJSON format |
| **GeoJSON** | Storing geographical information such as active fault lines and Turkish province boundaries |
| **GitHub** | Sharing code, tracking commits, and combining our work |
| **VS Code** | Writing, running, and testing our Python files |

We keep the Python packages needed to run the project in `requirements.txt`.

## Project Files

```text
SE307-19-earthquake-explorer/
├── .streamlit/
│   └── config.toml
├── background/
│   └── earth.jpg
├── data/
│   ├── earthquakes.csv
│   ├── turkey_provinces.geojson
│   └── active_faults.geojson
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
├── geospatial.py
├── export.py
├── requirements.txt
├── README.md
└── .gitignore
```

Each Python file has a specific role, which makes it easier for us to work on the project as a team.

- `dashboard.py` brings the application components together and displays the dashboard.
- `data_loader.py` loads and updates earthquake records.
- `filters.py` handles the earthquake filtering operations.
- `location_parser.py` helps identify geographical information from earthquake location descriptions.
- `earthquake_stats.py` calculates statistical summaries.
- `charts.py` creates the interactive charts.
- `map_view.py` creates the earthquake map visualizations.
- `fault_lines.py` loads and adds the active fault-line layer to the maps.
- `comparison.py` handles earthquake period comparison calculations.
- `geospatial.py` handles geographical processing and matching earthquake records to Turkish provinces.
- `export.py` handles CSV downloads.
- `data/active_faults.geojson` stores the geographical fault-line data.
- `data/earthquakes.csv` stores the local earthquake catalogue.
- `data/turkey_provinces.geojson` stores geographical boundaries of Turkish provinces for location-based analysis.

## How We Set Up the Project

We use **Python 3.12** for development. The same project can be set up on Windows or macOS.

### 1. Get the project files

We clone our repository and open the project folder:

```bash
git clone https://github.com/Fatmanur203478/SE307-19-earthquake-explorer.git
cd SE307-19-earthquake-explorer
```

We can also clone the repository through GitHub Desktop.

### 2. Create a Python environment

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

On a Mac with Conda installed, we can use this alternative instead of creating `.venv`:

```bash
conda create -n quake-explorer python=3.12 -y
conda activate quake-explorer
```

### 3. Install the libraries

After activating **one** of the environments above, we install the required packages:

```bash
python -m pip install -r requirements.txt
```

### 4. Run the dashboard

From the project folder, we run:

```bash
python -m streamlit run dashboard.py
```

The app opens in a browser, usually at `http://localhost:8501`. We leave the terminal running while using the dashboard.

## Where Our Data Comes From

We use historical earthquake records from the **USGS Earthquake Catalog**:

[USGS Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/search/)

Our local dataset is stored in `data/earthquakes.csv`. It contains the information needed to study earthquake magnitude, depth, time, and location.

The application can also retrieve new earthquake records directly from the USGS FDSN Event Web Service:

[USGS FDSN Event Web Service](https://earthquake.usgs.gov/fdsnws/event/1/)

When the user selects **Refresh Data**, the application checks the latest timestamp in the local archive and requests newer records, including a short overlap with existing records to capture updates. The retrieved data is converted into the project's CSV structure and merged with the existing archive.

Earthquake IDs are used to identify duplicate records. Existing records are preserved, and the updated archive is saved to `data/earthquakes.csv`. A timestamped backup of the previous CSV is created before the new archive replaces it.

The live refresh operation updates the local CSV file on the computer running the application. It does not automatically update the GitHub repository or the local datasets of other team members.

### Active Fault-Line Data

The active fault-line visualization uses the **GEM Global Active Faults Database**.

[ G​EM Global Active Faults Database ](https://github.com/GEMScienceTools/gem-global-active-faults)

The harmonized fault-line data is stored in `data/active_faults.geojson` and loaded by `fault_lines.py`.

The dataset contains geographical fault-line features represented as LineString geometries. These features are added to the earthquake maps as an optional visual layer.

**Dataset reference:**

Styron, R., & Pagani, M. (2020). The GEM Global Active Faults Database. *Earthquake Spectra, 36*(1_suppl), 160–180. https://doi.org/10.1177/8755293020944182

The dataset is licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**. Appropriate attribution and applicable license requirements must be followed when using or redistributing the dataset.

We will document the dataset's exact date range, download date, geographical coverage, and cleaning decisions after checking the final earthquake CSV file. We also need to be clear about the time zone used in the dashboard.

## Testing and Improvements

We have tested the dashboard locally and checked the main data processing and visualization features.

Our completed checks include:

- Verifying that country, region, magnitude, depth, and date filters work together.
- Checking that statistics, charts, map, tables, and CSV exports use the same filtered records.
- Testing country and region classification using earthquake location descriptions.
- Verifying the statistical calculations against the dataset.
- Testing the USGS data retrieval and archive merging process.
- Checking that duplicate earthquake IDs are removed during updates.
- Confirming that updated records are saved to the CSV archive and can be loaded again.
- Testing the dashboard's **Refresh Data** button.
- Checking that the existing archive is preserved and a backup is created during a successful update.
- Testing the Locations Map with earthquake markers.
- Testing the Density Map with geographical aggregation.
- Testing the Depth Map with depth-based colors.
- Checking the expanded geographical earthquake locations displayed on the map.
- Testing the active fault-line layer in all three map modes.
- Confirming that the active fault-line layer can be enabled and disabled using the checkbox.
- Testing earthquake activity comparisons across two selected date ranges.
- Checking regional earthquake comparisons and geographical classification.
- Verifying the Magnitude Category Analysis chart.

Our remaining improvements focus on:

- Completing final checks for empty results and missing values.
- Checking installation and application behavior on both Windows and macOS.
- Completing final integration and documentation checks with the team.

We will record the results of these checks, along with any remaining issues, in our final report.

## Current Limitations

- We analyze **past earthquake records**; we do not predict future events.
- Our results depend on the dates, locations, and completeness of the USGS data.
- To keep the Locations and Depth maps responsive, the current design displays up to **1,500 earthquake markers** at a time, while the statistics and other analyses use the matching records.
- The Density Map uses geographical aggregation, so individual earthquake markers are not displayed separately in this mode.
- Active fault-line information depends on the coverage and accuracy of the external GEM dataset.
- The live data refresh updates the local CSV archive on the computer running the application. Other users need to refresh their own local archives separately.
- The dashboard is designed for data exploration and educational purposes, not for earthquake prediction or emergency warnings.

## How We Work Together

We use one shared GitHub repository. Each of us works on a separate branch, commits changes from our own account, and opens a pull request before changes are merged into `main`.

We started by building separate modules for the dashboard, data, analysis, map, and setup. Now we are testing them together and improving the complete application step by step.

## Course Submission

Our instructor cancelled the Week 10 interim report, so we will submit the project once at the final. Our final submission will include:

- The complete Python project and the instructions needed to run it.
- An **8–12-page group report** explaining our problem, design choices, implementation, tests, limitations, and each member's contribution.
- A group presentation of approximately **10 minutes**, with every member explaining their own work.
- A short explanation of external code, libraries, data sources, and AI tools used in the project.

We will use the final deadline announced on STIX.

## Sources and Development Support

- **Earthquake data:** USGS Earthquake Catalog and USGS FDSN Event Web Service.
- **Active fault data:** GEM Global Active Faults Database.
- **Python libraries:** Streamlit, Pandas, NumPy, Plotly, and Requests, for the interface, data processing, calculations, and visualization.
- **AI support:** We used ChatGPT to help organize our project plan and review and improve the README wording. We will also report any additional AI assistance we use for coding or debugging in our final submission.
- **Other materials:** We will check the source and usage rights of any external images or code included in the final project.

---

*Earthquake Catalogue Explorer is our SE307 group project, developed to make historical earthquake data easier to explore through Python.*