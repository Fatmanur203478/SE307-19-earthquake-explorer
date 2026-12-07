# 🌍 Earthquake Catalogue Explorer

**SE307 – Programming with Python | Term Project**  
**Topic Code:** `SE307-19`  
**Team:** 5 students  
**Repository:** [SE307-19-earthquake-explorer](https://github.com/Fatmanur203478/SE307-19-earthquake-explorer)

## About Our Project

We are building **Earthquake Catalogue Explorer**, a Python-based dashboard that helps us explore historical earthquake records from the USGS Earthquake Catalog. Instead of looking through thousands of rows in a spreadsheet, we can filter the data, view earthquake locations on a world map, and understand the results through charts and statistics.

Our goal is to make earthquake data easier to explore and compare. The application is designed for **data analysis and visualization**, not for predicting future earthquakes or issuing emergency warnings.

We have a working first version of the dashboard. We are continuing to test the features, improve the visualizations, and bring the different parts of the project together.

## Our Team

We are a five-person team, and each of us is responsible for a different part of the Python application. We also work together on integration, testing, and the final report.

| Team member | Student number | GitHub | Main responsibilities | Files |
| --- | --- | --- | --- | --- |
| **Fatma Nur Fidan (Team Leader)** | 230201055 | [Fatmanur203478](https://github.com/Fatmanur203478) | Charts, statistics, README, `.gitignore`, and team coordination | `charts.py`, `statistics.py`, `README.md`, `.gitignore` |
| **Rümeysa Savaş** | 240201009 | [rumeysassvas](https://github.com/rumeysassvas) | Dashboard layout and earthquake filters | `dashboard.py`, `filters.py` |
| **Şehle Beyza Pişkinleblebici** | 230201046 | [SehleBeyza](https://github.com/SehleBeyza) | Loading and preparing data, CSV export | `data_loader.py`, `export.py`, `data/earthquakes.csv` |
| **Melike Sena Yiğit** | 230201080 | [melikesenayigit](https://github.com/melikesenayigit) | Interactive earthquake map and visual assets | `map_view.py`, `background/earth.jpg` |
| **Ecenur Kozkıran** | 230201053 | [Ecenur29](https://github.com/Ecenur29) | Application entry point, dependencies, setup checks, and testing | `app.py`, `requirements.txt`, test work |

These are our agreed responsibilities. We will describe our final contributions based on the work we actually complete and our GitHub commit history.

## What Our Application Does

Our current dashboard brings together the following features:

- **Earthquake filters:** We can narrow down records by magnitude, depth, and date.
- **Summary statistics:** We display the total number of matching records, data coverage, average magnitude, maximum magnitude, and average depth.
- **Five charts:**
  1. Magnitude Distribution
  2. Depth Distribution
  3. Magnitude vs Depth
  4. Daily Earthquake Activity
  5. Monthly Earthquake Activity
- **World map:** We can see earthquake locations and explore their magnitude information.
- **Recent records:** We can view the 10 most recent earthquakes in the selected data.
- **CSV download:** We can export the filtered records for further analysis.

Our first version runs locally in Streamlit. We are still checking that every filter updates the statistics, charts, map, table, and downloaded data consistently.

## Tools and Libraries

| Tool | How we use it |
| --- | --- |
| **Python** | Main programming language |
| **Streamlit** | Dashboard interface and filters |
| **Pandas** | Reading, filtering, and preparing data |
| **NumPy** | Numerical operations where needed |
| **Plotly** | Interactive charts and earthquake map |
| **GitHub** | Sharing code, tracking commits, and combining our work |
| **VS Code** | Writing, running, and testing our Python files |

We keep the Python packages needed to run the project in `requirements.txt`.

## Project Files

```text
SE307-19-earthquake-explorer/
├── background/
│   └── earth.jpg
├── data/
│   └── earthquakes.csv
├── app.py
├── dashboard.py
├── data_loader.py
├── filters.py
├── statistics.py
├── charts.py
├── map_view.py
├── export.py
├── requirements.txt
├── README.md
└── .gitignore
```

Each Python file has a specific role, which makes it easier for us to work on the project as a team. We will add test files as we develop them.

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

We will document the dataset's exact date range, download date, geographical coverage, and cleaning decisions after checking the final CSV file. We also need to be clear about the time zone used in the dashboard.

## Testing and Improvements

We have run the first dashboard version locally on macOS with Python 3.12. The statistics, charts, map, and recent-earthquakes table appear in the browser. This is our starting point, not our final test result.

Our next checks focus on:

- Making sure magnitude, depth, and date filters work as expected.
- Checking that all displayed results use the same filtered records.
- Verifying the statistical calculations against the dataset.
- Improving the readability of the magnitude chart and world map.
- Testing the CSV download and comparing it with the filtered table.
- Checking empty results, missing values, and installation on both Windows and macOS.

We will record the results of these checks, along with any remaining issues, in our final report.

## Current Limitations

- We analyze **past earthquake records**; we do not predict future events.
- Our results depend on the dates, locations, and completeness of the USGS data we downloaded.
- To keep the map responsive, the current design displays up to **1,500 earthquake markers** at a time, while the statistics and other analyses use the matching records. We will check the exact selection behavior as part of testing.
- The dashboard is still being improved, especially the map layout, graph readability, and consistency between filters and outputs.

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

- **Earthquake data:** USGS Earthquake Catalog.
- **Python libraries:** Streamlit, Pandas, NumPy, and Plotly, for the interface, data processing, calculations, and visualization.
- **AI support:** We used ChatGPT to help organize our project plan and review and improve the README wording. We will also report any additional AI assistance we use for coding or debugging in our final submission.
- **Other materials:** We will check the source and usage rights of any external images or code included in the final project.

---

*Earthquake Catalogue Explorer is our SE307 group project, developed to make historical earthquake data easier to explore through Python.*
