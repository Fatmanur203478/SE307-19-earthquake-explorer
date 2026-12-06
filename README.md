# 🌍 Earthquake Catalogue Explorer

**SE307 — Programming with Python | Term Project**  
**Topic Code:** `SE307-19`  
**Team Size:** 5  
**Repository:** [Fatmanur203478/SE307-19-earthquake-explorer](https://github.com/Fatmanur203478/SE307-19-earthquake-explorer)

> **Project status:** Under development. The features below describe the project's intended functionality based on the initial project documentation. Full integration, testing, and the final presentation are still in progress.

## 1. Project Overview

**Earthquake Catalogue Explorer** is a Python-based interactive dashboard for exploring **historical global earthquake records** from the USGS Earthquake Catalog. It is designed to help users filter earthquake events, examine basic statistics, compare distributions, and explore earthquake locations on an interactive world map.

**Project goal:** Turn earthquake catalog data into an accessible, transparent, and reusable analysis tool rather than a static table of records.

**Scope:** The application analyzes *recorded earthquakes*. It does **not** predict future earthquakes, estimate personal earthquake risk, or provide emergency warnings.

## 2. Team Members and Responsibilities

> **Team details:** The names and student numbers below have been provided by the team leader. Verify the GitHub usernames with each teammate. The assignments reflect the team's current work distribution; the final contribution descriptions must match actual GitHub commits and completed work.

| Team Member | Student Number | GitHub Username | Responsibility | Assigned Files |
| --- | --- | --- | --- | --- |
| **Fatma Nur Fidan (Team Leader)** | `230201055` | [`Fatmanur203478`](https://github.com/Fatmanur203478) | Charts, statistical calculations, README maintenance, `.gitignore` maintenance, and project coordination | `charts.py`, `statistics.py`, `README.md`, `.gitignore` |
| **Rümeysa Savaş** | `240201009` | [`rumeysassvas`](https://github.com/rumeysassvas) | Main dashboard and interactive filtering; integration of dashboard controls | `dashboard.py`, `filters.py` |
| **Şehle Beyza Pişkinleblebici** | `230201046` | [`SehleBeyza`](https://github.com/SehleBeyza) | Loading and preparing the earthquake dataset; CSV export | `data_loader.py`, `export.py`, `data/earthquakes.csv` |
| **Melike Sena Yiğit** | `230201080` | [`melikesenayigit`](https://github.com/melikesenayigit) | Interactive map and map-related visual assets | `map_view.py`, `background/earth.jpg` |
| **Ecenur Kozkıran** | `230201053` | [`Ecenur29`](https://github.com/Ecenur29) | Application entry/integration support, dependencies, setup checks, and software testing | `app.py`, `requirements.txt`, test work (as added) |

**Shared responsibilities:** All five members review integration, test the application, explain the design, contribute to the final report, and appear in the presentation video. Every team member commits their own changes through their own GitHub account throughout the project.

**Contribution tracking:** The table above is a task allocation, **not a claim that all work has already been completed**. Update the final report's contributions section to reflect actual work and the GitHub commit history.

## 3. Main Features

The planned application includes:

- **Interactive dashboard:** A user-friendly interface developed in Streamlit.
- **Magnitude filtering:** Select a minimum and maximum earthquake magnitude.
- **Depth filtering:** Select earthquakes within a specified depth range.
- **Date filtering:** Restrict records to a selected date interval.
- **Statistical overview:** Display the number of matching earthquakes, data coverage, average magnitude, maximum magnitude, and average depth.
- **Five data visualizations:**
  1. Magnitude Distribution
  2. Depth Distribution
  3. Magnitude vs. Depth
  4. Daily Earthquake Activity
  5. Monthly Earthquake Activity
- **Interactive world map:** Display earthquake locations with magnitude-based markers and additional information on hover.
- **Latest earthquakes:** Show the 10 most recent records matching the selected filters.
- **CSV export:** Allow users to download all records matching the current filters.

**Integration requirement:** Dashboard statistics, charts, map, recent-events table, and downloaded CSV should consistently reflect the same active filters. Features should be tested in the completed application before being marked as finished.

## 4. Technologies and Libraries

| Technology | Purpose |
| --- | --- |
| **Python** | Main programming language and application logic |
| **Streamlit** | Interactive dashboard and user controls |
| **Pandas** | Loading, cleaning, filtering, and exporting tabular data |
| **NumPy** | Numerical calculations where required |
| **Plotly** | Interactive charts and geographic visualization |
| **Git & GitHub** | Version control, individual commits, pull requests, and collaboration |

Installed Python dependencies are specified in `requirements.txt`. No separate HTML/CSS/JavaScript application is required for the main functionality.

## 5. Repository Structure

The intended project structure is:

```text
SE307-19-earthquake-explorer/
├── background/
│   └── earth.jpg             # Background image asset
├── data/
│   └── earthquakes.csv      # Earthquake dataset
├── app.py                   # Application entry / integration support
├── dashboard.py             # Streamlit dashboard
├── data_loader.py           # Data import and preparation
├── filters.py               # Filter functions
├── statistics.py            # Statistical calculations
├── map_view.py              # Geographic visualization
├── charts.py                # Data analysis charts
├── export.py                # CSV export
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── .gitignore               # Files excluded from Git tracking
```

Test files may be added as the project progresses; only include them in this tree once they exist in the repository.

## 6. Installation and Setup

### Prerequisites

- Python installed (the team should use a consistent version)
- Git or GitHub Desktop to clone the repository
- A terminal, such as the VS Code terminal

### Step 1 — Clone the repository

```bash
git clone https://github.com/Fatmanur203478/SE307-19-earthquake-explorer.git
cd SE307-19-earthquake-explorer
```

You may also use **GitHub Desktop → File → Clone repository** instead of the `git clone` command.

### Step 2 — Create a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
```

**macOS / Linux:**

```bash
python3 -m venv .venv
```

### Step 3 — Activate the environment

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### Step 4 — Install dependencies

With the virtual environment active:

```bash
python -m pip install -r requirements.txt
```

## 7. Run the Application

From the project root, with the virtual environment active:

```bash
python -m streamlit run dashboard.py
```

Streamlit normally opens the dashboard in a web browser. The original project documentation identifies `dashboard.py` as the Streamlit entry point; the team should verify this after integration and adjust the command here if the final entry point changes.

If the dashboard reports a missing file or dependency, verify that the project files were merged, `data/earthquakes.csv` exists, and the dependencies from `requirements.txt` are installed.

## 8. Data Source and Data Handling

The earthquake records are based on the **USGS Earthquake Catalog**:

- Catalog: https://earthquake.usgs.gov/earthquakes/search/
- Local dataset used by the application: `data/earthquakes.csv`

The dataset is intended to contain the information required for temporal, magnitude, depth, and geographic analyses. The team should document the **actual download date, covered date range, geographical scope, and any cleaning steps** when the dataset is finalized.

**Data-handling principles:**

- Validate numeric magnitude, depth, latitude, and longitude fields before using them.
- Treat missing, invalid, or duplicate values consistently and document these decisions.
- Clearly identify the time zone used for displayed dates/times.
- Do not store personal information, passwords, or health records.

## 9. Testing and Quality Checks

The final version should be checked for:

1. **Setup:** A new environment can install dependencies and launch the application using this README.
2. **Filters:** Magnitude, depth, and date filters return the expected records.
3. **Consistency:** Counts, charts, map locations, latest-records list, and exports reflect the active filters.
4. **Edge cases:** Empty results, missing data, invalid dates, and unusual values are handled without crashing.
5. **CSV export:** Downloaded rows match the selected records.
6. **Cross-platform support:** The project can be run on both Windows and macOS.

Document the final test outcomes and any unresolved issues in the final report. These checks are a **test plan**, not a statement that every test has already passed.

## 10. Known Limitations

- The application analyzes historical earthquake catalog data; it **does not predict earthquakes** or issue safety alerts.
- Based on the initial README, the map may show **up to 1,500 earthquake markers at one time** for performance, while statistics, charts, and CSV export use all filtered records. Verify this behavior in the integrated application.
- Results depend on the geographical coverage, date range, completeness, and update time of the downloaded dataset.
- Earthquake catalog completeness may differ by region and magnitude; comparisons should be interpreted accordingly.

## 11. Team Workflow

- One shared GitHub repository is used for the project.
- Every member creates a feature branch for their assigned work.
- Changes are committed regularly from each member's own GitHub account.
- A pull request is opened and reviewed before merging into `main`.
- `main` should be kept in a working state as the project is integrated.
- The final report includes member-by-member contributions consistent with the commit history.

**Suggested branches:** `feature/dashboard`, `feature/charts`, `feature/data-management`, `feature/map`, and `feature/project-tests`.

## 12. Final Deliverables

The instructor requires a **single final submission** to STIX and GitHub; the previously described Week 10 interim report has been cancelled.

Final submission items:

- Complete, runnable Python source code
- Updated README with installation steps, data sources, folder structure, responsibilities, and video link
- **Final report (8–12 pages for a group of five)** covering the problem, design, code decisions, testing, limitations, and individual contributions
- **Presentation video (approximately 10 minutes total)** in which **all five members appear and explain their own contributions**
- Brief disclosure of external code, libraries, and AI tools used, including their purpose

**Presentation video link:** `[TO BE ADDED BEFORE FINAL SUBMISSION]`

**Final STIX deadline:** `[TO BE ADDED WHEN ANNOUNCED BY THE INSTRUCTOR]`

## 13. External Resources and AI Tool Disclosure

- **Data source:** USGS Earthquake Catalog — historical earthquake data.
- **Libraries:** Python, Streamlit, Pandas, NumPy, and Plotly — application development, data analysis, and visualization.
- **AI assistance:** ChatGPT (OpenAI) was used to support the planning, organization, and revision of this README. The team should disclose any further AI-assisted coding, debugging, or documentation in the final submission according to actual use.
- **Third-party code or other assets:** `[Record the source, license/attribution if applicable, and purpose for any externally sourced code, images, or other assets; otherwise state none after verification.]`

---

**Earthquake Catalogue Explorer (SE307-19)** — A collaborative Python project for exploring and visualizing historical earthquake records.

