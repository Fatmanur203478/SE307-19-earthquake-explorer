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
| **Fatma Nur Fidan (Team Leader)** | 230201055 | [Fatmanur203478](https://github.com/Fatmanur203478) | Fixing and improving the six original charts, filter-based statistics, magnitude categories, Top 10 analysis, date-range and country comparisons, selected-event cards, PNG exports, dashboard integration, testing, documentation, and team coordination | `charts.py`, `earthquake_stats.py`, `comparison.py`, `dashboard.py`, `event_analysis.py`, `map_view.py`, `README.md`, `.gitignore` |
| **Rümeysa Savaş** | 240201009 | [rumeysassvas](https://github.com/rumeysassvas) | Dashboard development and integration, earthquake filtering, USGS API data retrieval and live refresh, duplicate prevention and data backup, interactive location, density, and depth maps, active fault-line integration, map improvements, Turkey province-based geographical matching using GeoJSON, dashboard navigation and testing | `dashboard.py`, `filters.py`, `location_parser.py`, `data_loader.py`, `fault_lines.py`, `geospatial.py`, `data/active_faults.geojson`, `data/turkey_provinces.geojson`, `map_view.py` |
| **Sehle Beyza Pişkinleblebici** | 230201046 | [SehleBeyza](https://github.com/SehleBeyza) | Loading and preparing earthquake data, and CSV export | `data_loader.py`, `export.py`, `data/earthquakes.csv` |
| **Melike Sena Yiğit** | 230201080 | [melikesenayigit](https://github.com/melikesenayigit) | Interactive earthquake map and visual assets | `map_view.py`, `background/earth.jpg` |
| **Ecenur Kozkıran** | 230201053 | [Ecenur29](https://github.com/Ecenur29) | Application entry point, dependencies, setup checks, and testing | `app.py`, `requirements.txt`, test work |

These are our agreed responsibilities. We will describe our final contributions based on the work we actually complete and our GitHub commit history.

### What I Worked On — Fatma Nur Fidan

My main part of the project was **charts, statistics, and comparisons**. As our dashboard grew, I also worked on fixing display problems, connecting the analysis features to the existing filters, and making the results easier to understand. Since this is a group project, I made these changes within our shared application rather than rebuilding the parts my teammates were responsible for.

**Fixing and improving the charts.** One of the first problems I worked on was the **Magnitude Distribution** graph, which was not displaying as expected. I corrected the plotting code and removed a repeated magnitude histogram so it would appear only once. I then went through our five existing charts — **Magnitude Distribution, Depth Distribution, Magnitude vs Depth, Daily Earthquake Activity, and Monthly Earthquake Activity** — and improved how they were displayed and how they responded to the selected data. I also checked the daily and monthly activity views to make it easier to follow changes in earthquake activity over time.

**Statistics that follow the filters.** I developed the calculations in `earthquake_stats.py` and connected them to the filtered records shown in the dashboard. These include the total number of earthquakes, average and maximum magnitude, average and maximum depth, median depth, and the number of events with magnitudes **5.0+, 6.0+, and 7.0+**. I adjusted where some of the results appear, placing extra magnitude and depth information near the relevant graphs instead of crowding the main dashboard. I also added short information popovers so users can understand what a chart or statistic means without having all the explanations open all the time.

**Magnitude Category Analysis.** After improving the original five charts, I added another chart to group earthquakes into magnitude ranges: **below 2.5, 2.5–3.9, 4.0–4.9, 5.0–5.9, 6.0–6.9, and 7.0 or higher**. The groups do not overlap, and their counts are calculated from the current dataset. This made it easier to compare how frequently smaller and larger earthquakes occurred.

**Comparing two time periods.** I added `comparison.py` to calculate earthquake statistics for **two different date ranges (Period A and Period B)**. The comparison includes the number of earthquakes, daily averages, magnitude values, and depth values, with a chart to make the differences easier to see. I made sure this section uses the two dates chosen for the comparison rather than accidentally restricting both periods to the main dashboard's date filter.

**Comparing two countries.** I expanded the comparison work so users can select **two different countries** and compare their earthquake counts, average and maximum magnitudes, and average depths. I also added a comparison chart. The dashboard gives a warning if the same country is selected twice. This feature uses the geographical information prepared by the other parts of our project.

**Daily/monthly trends and the largest earthquakes.** Along with improving the daily and monthly charts, I worked on the statistics and display of the **Top 10 Largest Earthquakes** section. This helps users look at the strongest recorded events in the selected data rather than only looking at the overall averages. I kept these results connected to the dashboard filters so the different sections remain consistent.

**Selected Event Analysis.** Near the end of the project, I added `event_analysis.py` and connected it to `dashboard.py`. Users can choose up to **three earthquakes** from the latest **250 records matching their filters** and open separate detail cards. Each card shows the event's time and location, magnitude, depth, depth category, available technical information, and comparisons with the filtered data, including average magnitude and median depth. The relative magnitude comparison describes the dataset; it is **not** a prediction of earthquake danger.

**PNG export and final layout improvements.** I added PNG export settings for the supported Plotly charts, comparison charts, and maps, so we can save figures for the report or presentation using the camera icon. I also made smaller layout adjustments in `dashboard.py` and `map_view.py`, including reducing unnecessary map space and making the chart/statistics sections more readable. These were integration and presentation changes alongside my teammates' main dashboard and map work.

I also helped coordinate the work through GitHub, updated the README and `.gitignore`, checked how the modules worked together, and tested my final changes on macOS using Python 3.12 and Streamlit.

## What Our Application Does

Our current dashboard brings together the following features:

- **Earthquake filters:** We can narrow down records by country, region, magnitude, depth, and date.
- **Summary statistics:** We display the total number of matching records, selected data percentage, average magnitude, maximum magnitude, and average depth. Additional magnitude and depth statistics are shown beside the related charts and are calculated from the selected records.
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
- **Selected Event Analysis:** We can select up to three events from the latest 250 records matching the active filters. Detailed cards present magnitude, depth, location, timestamp, depth category, technical USGS fields, and comparisons with the filtered dataset. The relative magnitude rank is descriptive, not an earthquake-risk prediction.
- **PNG chart export:** We can save supported Plotly charts and maps as PNG images using the camera icon in the plot toolbar. We tested this with the Magnitude Distribution chart.
- **Period Comparison:** Allows us to compare earthquake activity across two selected date ranges, including event counts, daily averages, magnitude and depth statistics, and a comparison chart.
- **Regional Comparison:** Allows us to compare two selected countries using earthquake counts, magnitude and depth summaries, and a comparison chart.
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
├── event_analysis.py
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
- `comparison.py` handles earthquake period and regional comparison calculations.
- `event_analysis.py` builds detailed analysis cards for user-selected earthquake records.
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
- Selecting multiple earthquake records and displaying detailed analysis cards.
- Downloading the Magnitude Distribution chart as a PNG file.
- Running the updated application locally on macOS with Python 3.12.

### Checks I Made for My Contributions

While developing my part, I mainly used **manual checks in Streamlit**, along with Python syntax checks. These are the checks I carried out rather than a claim that every possible case has been covered:

- Reopened **Magnitude Distribution** after correcting the display problem and checked that the duplicate histogram was no longer shown.
- Reviewed the original five charts and checked their display after changing magnitude, depth, and date selections, including the daily and monthly activity views.
- Checked that the summary values and additional magnitude/depth statistics were calculated from the records that matched the selected filters.
- Checked the six magnitude-category counts against the records with valid magnitude values, so an event was not counted in two categories.
- Tested **Period A / Period B** with different date ranges and checked the comparison table and daily-average chart.
- Compared **Japan and Türkiye** as two example countries, checked the resulting summaries and chart, and verified that selecting the same country twice shows a warning.
- Reviewed the **Top 10 Largest Earthquakes** section together with the filtered data and the other statistics.
- Opened one and then multiple **Selected Event Analysis** cards to check their magnitude, depth, time, location, and comparison fields. We also kept the selection limited to three events in the code.
- Downloaded `magnitude_distribution.png`, opened the saved image, and checked that the histogram and both axis labels were visible. This confirms the PNG export for that graph; the other export options are available but were not all manually checked one by one.
- Ran Python syntax checks for the changed files and used `git diff --check` before the final commit to remove trailing-whitespace warnings.
- Ran the dashboard from a fresh GitHub clone on a **Mac with Python 3.12**, installed packages from `requirements.txt`, and confirmed that the final Streamlit app opened locally.

I used these checks to catch problems during development. Final cross-platform testing and any remaining edge cases can be covered in our group report.

### Windows Setup and Testing — Melike Sena Yiğit

I set up the complete application on Windows and tested the main dashboard features, so the team can confirm that the project also runs outside macOS.

**Environment and installation.** I performed a fresh installation on **Windows 11 Home** using **Python 3.12.10** on 17 December 2026. I cloned the repository, created a virtual environment with `python -m venv .venv`, installed the required packages with `pip install -r requirements.txt`, and started the dashboard with `python -m streamlit run dashboard.py`. The application opened in the browser through localhost, and the local earthquake archive loaded **24,417 earthquake records** without errors.

**Checks I completed:**

- Confirmed that the documented installation steps work on Windows from a fresh clone, including all required packages (Streamlit, Pandas, NumPy, Plotly, GeoPandas, and Requests).
- Verified that the dashboard opens and loads the earthquake dataset without any errors.
- Tested the **Regional Comparison** feature with two countries (**Japan: 859** matching records, **Türkiye: 38** matching records) and checked the resulting summaries.
- Tested the **Period Comparison** feature with two different date ranges and confirmed that the results are displayed correctly.
- Downloaded a chart as a PNG file (`country_earthquake_comparison.png`) using the export option and confirmed the saved image.
- Downloaded earthquake records as a CSV file (`top_10_largest_earthquakes.csv`) and confirmed the exported file.
- Tested the empty-result behavior by setting the minimum magnitude to **9.9**: the dashboard correctly displays the "No earthquakes found. Please adjust your filters." warning instead of raising an error.

These checks complete the Windows side of our cross-platform installation check. The macOS side was tested by Fatma Nur, as described in her section above.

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
- **AI support:** We used ChatGPT as a support tool during planning, coding, debugging, and documentation. For my part, I used it to discuss chart and statistics logic, work through the magnitude graph problem, get ideas for the comparison and selected-event features, review code changes, understand errors, and improve the README. Some code was drafted or revised with AI assistance, but I reviewed the changes, integrated them with our existing project, and tested the results in VS Code and Streamlit. We are including this information so it is clear how AI helped us and what we checked ourselves.
- **Other materials:** We will check the source and usage rights of any external images or code included in the final project.

---

*Earthquake Catalogue Explorer is our SE307 group project, developed to make historical earthquake data easier to explore through Python.*