# BP Journal - Development Conversation History

Date: 17 December 2026

## 1. Project initialization

The project name was finalized as BP Journal. We discussed whether the GitHub repository should be called `BP-Journal` or `BPJournal` and settled on `BP-Journal`.

The project was given the subtitle **Home Blood Pressure Tracking, Analytics and Reporting**. The suggested Python package name was `bp_journal`.

We discussed initializing the repository without automatically generating a README, license or `.gitignore`, so that the research file could be the first commit.

## 2. Creating `research.md`

We discussed the problem of maintaining home blood pressure records using a digital blood pressure monitor. The monitor has a limited memory of 60 readings, and keeping older readings through photographs makes reviewing previous records during consultations difficult.

The proposed solution was a Python-based tool for storing, reviewing and reporting blood pressure readings.

The research discussion covered:

- Preserving older readings independently of the monitor's memory.
- Importing CSV data and validating readings.
- Displaying trends and descriptive statistics.
- Generating PDF reports for consultations.
- Keeping the tool focused on record management rather than medical diagnosis.

The research was expanded to compare the proposed solution with Microsoft Excel and MedM. We discussed adding sources, a feature comparison table and the gap that BP Journal would address.

We also discussed making `research.md` the first commit in the GitHub repository.

## 3. Fieldwork documentation

We discussed documenting the fieldwork and the conversations that informed the solution in `fieldwork.md`.

The discussion included how the findings affected the choice of features and the direction of the project. The focus was on making older blood pressure records easier to preserve and retrieve, rather than relying exclusively on the monitor's internal memory.

## 4. Python development environment and implementation

The project was set up locally on Windows and the development environment included a Python virtual environment named `.venv` and a `requirements.txt` file for the project's dependencies. The package installation steps included:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The dependencies included:

| Dependency | Purpose                          |
| ---------- | -------------------------------- |
| Streamlit  | Web application interface        |
| pandas     | CSV handling and data processing |
| Plotly     | Interactive charts               |
| Matplotlib | Charts and visualizations        |
| ReportLab  | PDF report generation            |
| pytest     | Automated testing                |

The development work focused on blood pressure record storage, data validation, analytics and PDF reporting. AI assistance was used for planning, data processing, report generation and documentation.

## 5. Updating the final `README.md`

The final README package was prepared to document the project and make it easier for someone else to understand, install and use BP Journal.

The README covered:

- Project branding and introduction.
- Project workflow and features.
- Application screenshots.
- Installation and setup instructions.
- Instructions for using the application.
- Dataset information.
- Testing.
- Limitations.

This was the final README update covered by this development history.
