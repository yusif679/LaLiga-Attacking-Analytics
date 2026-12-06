# ⚽ La Liga Attacking Analytics

Interactive visual analytics dashboard for exploring and comparing attacking performance in La Liga across five seasons, from 2014/15 through 2018/19.

Built with Python, pandas, Plotly and Streamlit as an academic project for Visualization and Visual Analytics at the University of Debrecen.

## Live Dashboard

**[Launch La Liga Attacking Analytics](https://yusif-laliga.streamlit.app/)**

The application is deployed on Streamlit Community Cloud and can be accessed directly through a web browser without installing Python or any additional dependencies.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://yusif-laliga.streamlit.app/)

## Project Objectives

The dashboard aims to support meaningful exploration of football data through interactive visualizations. Users can investigate goalscoring efficiency, finishing performance, spatial shot patterns, player performance over time and statistical relationships between attacking metrics.

## Dataset

The project uses player-season and shot-level datasets obtained from Understat.

| Dataset Information | Value |
|---|---|
| Competition | Spanish La Liga |
| Seasons | 2014/15–2018/19 |
| Number of seasons | 5 |
| Player-season records | 2,691 |
| Shot records | 45,737 |
| CSV files | 10 |

Data source: [Understat](https://understat.com/league/La_liga)

## Analytical Questions

The dashboard is designed to address the following analytical questions:

| Analytical Question | Visualization |
|---|---|
| Which forwards are the most efficient goalscorers relative to their playing time? | Goals per 90 |
| Which players outperform or underperform their expected goals? | Goals vs xG |
| From which areas of the pitch do players attempt their shots, and how successful are those attempts? | Player Shot Map |
| How does attacking performance evolve across multiple seasons, and how do different players compare? | Player Trends |
| Which attacking performance metrics have strong or weak statistical relationships? | Correlations |

Each visualization is selected according to the characteristics of the data and the corresponding analytical question.

## Features

### Overview

- Season-specific dataset summary.
- Introduction to the dashboard and available analytical tools.

### 1. Goals per 90

- Horizontal bar chart displaying the most efficient forwards.
- Season, club and minimum-minute filters.
- Comparison of goalscoring efficiency relative to playing time.

### 2. Goals vs xG

- Interactive scatter plot comparing actual and expected goals.
- Identification of players who outperform or underperform their expected goals.
- Interactive filtering and hover information.

### 3. Player Shot Map

- Spatial visualization of shot locations on a football pitch.
- Player searching and selection.
- Visualization of shot outcomes.
- Interactive zooming and shot-level hover information.

### 4. Player Trends

- Interactive time-series visualization across five seasons.
- Multiple-player selection and comparison.
- Selectable season range.
- Eight attacking performance metrics.
- Identification of changes in player performance over time.
- Supporting data table for detailed analysis.

### 5. Correlations

- Pearson correlation heatmap of attacking statistics.
- Identification of positive, negative and weak statistical relationships.
- Season-specific analysis of attacking performance variables.

## Data Preparation and Methodology

The project uses Understat player-season and shot CSV datasets, with one file of each type per season.

The main data preparation steps include:

- Loading and combining datasets from five seasons.
- Extracting season labels from CSV filenames.
- Filtering players by season, club and position.
- Handling multiple club names for transferred players.
- Creating derived performance metrics, including goals per 90 and xG per 90.
- Restructuring player-season records for temporal analysis.
- Handling missing seasons and undefined performance rates.
- Calculating Pearson correlation coefficients between attacking statistics.

### Derived Metrics

Goals per 90 and xG per 90 are calculated as follows:

```text
Goals per 90 = (Goals / Minutes played) × 90

xG per 90 = (Expected goals / Minutes played) × 90
```

These metrics allow players with different amounts of playing time to be compared on a standardized basis.

Missing seasons and undefined rates are not treated as zero. Transferred players' statistics represent their full season rather than individual club spells.

Correlation does not imply causation.

## Visualization and Design

The dashboard combines five visualization techniques:

| Visualization Type | Analytical Purpose |
|---|---|
| Horizontal bar chart | Ranking and comparative analysis |
| Scatter plot | Multivariate analysis and outlier identification |
| Spatial shot map | Spatial distribution and shot outcome analysis |
| Time-series line chart | Temporal analysis and player comparison |
| Correlation heatmap | Statistical relationship analysis |

Interactive filtering, searching, selection, hover information and zooming allow users to explore the dataset from different perspectives.

## Technologies Used

- **Python** — application development.
- **pandas** — data preparation and manipulation.
- **Plotly** — interactive data visualizations.
- **Streamlit** — interactive dashboard interface.
- **Streamlit Community Cloud** — cloud deployment and application hosting.
- **Git and GitHub** — version control and project distribution.

Plotly is a visualization library listed on [PyViz.org](https://pyviz.org/).

## Deployment

The application is hosted on Streamlit Community Cloud and connected to this GitHub repository.

Deployment configuration:

| Configuration | Value |
|---|---|
| Repository | yusif679/LaLiga-Attacking-Analytics |
| Branch | master |
| Application entry point | src/app.py |
| Dependency configuration | requirements.txt |
| Hosting platform | Streamlit Community Cloud |

The cloud platform manages the application environment, installs the required dependencies and runs the Streamlit dashboard.

Changes pushed to the connected GitHub branch can be reflected in the deployed application.

Live application: [https://yusif-laliga.streamlit.app/](https://yusif-laliga.streamlit.app/)

## Run Locally

Alternatively, the application can be downloaded and executed locally.

### 1. Clone the repository

```bash
git clone https://github.com/yusif679/LaLiga-Attacking-Analytics.git
cd LaLiga-Attacking-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install the dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch the dashboard

```bash
python -m streamlit run src/app.py
```

The dashboard will be accessible at:

http://localhost:8501

## Project Structure

```text
LaLiga-Attacking-Analytics/
├── data/                 # Five player CSVs and five shot CSVs
├── src/
│   ├── app.py            # Streamlit dashboard and controls
│   ├── analysis.py       # Data loading and performance calculations
│   └── visualizations.py # Reusable Plotly charts
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

Run the following command for dataset checks and season-specific forward rankings:

```bash
python src/analysis.py
```

Run the following command for the standalone bar chart:

```bash
python src/visualizations.py
```

## Academic Information

- **University:** University of Debrecen
- **Faculty:** Faculty of Informatics
- **Course:** Visualization and Visual Analytics
- **Author:** Yusif Mammadov

## Data Source

[Understat — La Liga Statistics](https://understat.com/league/La_liga)