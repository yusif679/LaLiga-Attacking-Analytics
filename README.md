# La Liga Attacking Analytics

Interactive visual analytics dashboard for attacking performance in La Liga, covering 2014/15 through 2018/19. Built with Python, pandas, Plotly and Streamlit.

## Features

- Overview: season-specific dataset summary.
- Goals per 90: top forwards with club and minimum-minute filters.
- Goals vs xG: interactive comparison of actual and expected goals.
- Player Shot Map: shot locations and outcomes on a football pitch.
- Correlations: Pearson correlation heatmap of attacking statistics.
- Player Trends: compare multiple players across seasons using eight attacking metrics.

## Data and methodology

The project uses Understat player-season and shot CSV datasets, one of each per season. Season labels are derived from filenames. Goals per 90 and xG per 90 are calculated as the corresponding season total divided by minutes played, multiplied by 90. Missing seasons and undefined rates are not treated as zero. Transferred players' statistics represent their full season rather than individual club spells. Correlation does not imply causation.

## Run locally

From the repository root, with Python installed:

```bash
python -m venv .venv
# Windows Git Bash:
source .venv/Scripts/activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run src/app.py
```

## Project structure

```text
data/                 # Five player CSVs and five shot CSVs
src/app.py            # Streamlit dashboard and controls
src/analysis.py       # Data loading and performance calculations
src/visualizations.py # Reusable Plotly charts
requirements.txt      # Python dependencies
```

Run `python src/analysis.py` for dataset checks and season-specific forward rankings. Run `python src/visualizations.py` for the standalone bar chart.

Data source: [Understat](https://understat.com/league/La_liga).

Academic project for Visualization and Visual Analytics, University of Debrecen.
