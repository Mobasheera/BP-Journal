<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/bp-journal-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/bp-journal-light.svg">
    <img src="assets/bp-journal-light.svg" alt="BP Journal logo" width="108">
  </picture>
  <h1>BP Journal</h1>
  <p><strong>From home measurements to organized health records.</strong></p>
  <p>Home blood pressure tracking, analytics and reporting.</p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
    <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
    <img src="https://img.shields.io/badge/Storage-Local%20CSV-64748B" alt="Local CSV storage">
    <img src="https://img.shields.io/badge/Reports-PDF-B91C1C" alt="PDF reports">
  </p>
  <p>
    <a href="#overview">Overview</a> ·
    <a href="#features">Features</a> ·
    <a href="#getting-started">Getting Started</a> ·
    <a href="#actual-output">Actual Output</a> ·
    <a href="#demonstration">Demo</a>
  </p>
</div>

---

## Overview

BP Journal is an offline, Python-based application that helps individuals record, organize and visualize home blood pressure and pulse measurements. It turns scattered readings into structured records, interactive charts, descriptive statistics and printable PDF reports for medical consultations.

The application is designed to preserve measurements beyond a blood pressure monitor's limited memory capacity without requiring a cloud account, subscription or external API.

<p align="center">
  <img src="screenshots/dashboard.png" alt="BP Journal dashboard with the manual entry form and summary statistics" width="100%">
  <br><em>Dashboard and manual reading entry.</em>
</p>

## Problem Statement

Many home blood pressure monitors have limited memory. The monitor used in this project, an AccuSure AS Series, stores up to 60 measurements and overwrites its oldest record when the memory is full. The existing alternative is to photograph individual readings, but older photographs can be difficult to find and may be deleted when phone storage runs low.

During a medical consultation, searching through multiple photographs makes reviewing historical measurements inconvenient for both the patient and the doctor. BP Journal addresses this problem by providing a dedicated record management and reporting workflow.

### Fieldwork and intended users

| Detail                            | Information                                                        |
| --------------------------------- | ------------------------------------------------------------------ |
| Primary beneficiary               | My father, a home blood pressure monitor user                      |
| Secondary beneficiary             | His consulting doctor                                              |
| Place                             | Home                                                               |
| Fieldwork and data retrieval date | 17 December 2026                                                   |
| Fieldwork duration                | More than 20 minutes                                               |
| Measurement device                | AccuSure AS Series automatic upper-arm monitor                     |
| Dataset                           | 40 genuine stored measurements, manually retrieved and transcribed |

The tool was designed around the actual record-keeping difficulties identified during fieldwork, rather than around medical diagnosis or prediction. Supporting documentation is available in [research.md](research.md), [fieldwork.md](fieldwork.md) and the [evidence folder](evidence/).

## Features

| Feature                    | Description                                                                             |
| -------------------------- | --------------------------------------------------------------------------------------- |
| Manual reading entry       | Record systolic pressure, diastolic pressure and pulse with measurement date and time.  |
| Persistent storage         | Save working records locally so they remain available after restarting the application. |
| CSV import and export      | Import compatible datasets and download all or currently displayed records.             |
| Data validation            | Detect malformed numerical values, missing required columns and duplicate reading IDs.  |
| Device range warnings      | Flag values outside the documented device measurement limits for manual verification.   |
| Statistical summaries      | Calculate the average, minimum and maximum for each measurement.                        |
| Interactive visualizations | Explore blood pressure and pulse trends using Plotly charts.                            |
| Date filtering             | Filter dated records by a selected date range, or view undated records separately.      |
| Monthly comparison         | Compare monthly averages and reading counts when measurement dates are available.       |
| PDF reporting              | Generate a consolidated, printable report for the currently displayed measurements.     |

<p align="center">
  <img src="screenshots/trends.png" alt="Interactive systolic and diastolic blood pressure trends and pulse graph" width="100%">
  <br><em>Interactive blood pressure and pulse trend visualizations.</em>
</p>

### Consultation reports

The PDF report combines the selected measurements, summary statistics, historical charts, data quality information and measurement history in a portable format. It also identifies missing measurement dates and includes a medical disclaimer. The doctor can review the report without installing the application.

<p align="center">
  <img src="screenshots/report-export.png" alt="Measurement history and downloadable PDF consultation report" width="100%">
  <br><em>Measurement history, CSV export and PDF report generation.</em>
</p>

## How It Works

```mermaid
flowchart TD
    A[Home blood pressure monitor] --> B[Manual entry or CSV import]
    B --> C[Local CSV storage]
    C --> D[Data validation and quality checks]
    D --> E[Record selection and filtering]
    E --> F[Descriptive statistics]
    E --> G[Historical record table]
    F --> H[Interactive charts]
    F --> I[PDF consultation report]
    G --> I
    E --> J[Printable charts]
    J --> I
```

The application starts by reading `data.csv` into a private working copy. The data management module validates the measurements, calculates descriptive statistics and supports filtering. Streamlit provides the interface, Plotly renders interactive charts, and ReportLab and Matplotlib produce the PDF report.

## Tech Stack

| Technology     | Purpose                                              |
| -------------- | ---------------------------------------------------- |
| Python 3.12    | Core application logic                               |
| Streamlit      | Local browser-based user interface                   |
| Pandas         | Data ingestion, validation, filtering and statistics |
| Plotly         | Interactive charts                                   |
| Matplotlib     | Static charts for printable reports                  |
| ReportLab      | PDF report generation                                |
| CSV            | Original dataset and persistent local storage        |
| Git and GitHub | Version control and project documentation            |

No AI model, database server or external API is required to run the application. AI tools were used during development, not to generate the collected measurements or make medical decisions.

## Getting Started

### Prerequisites

- Python 3.12
- Git
- A web browser

Internet access is required to clone the repository and install dependencies. Normal application operation is local.

### 1. Clone the repository

```powershell
git clone https://github.com/Mobasheera/BP-Journal.git
cd BP-Journal
```

### 2. Create and activate a virtual environment

Windows (PowerShell):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux / macOS (if Python 3.12 is installed):

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### 4. Launch BP Journal

```bash
python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
```

Open **http://127.0.0.1:8501** in your browser. The first launch automatically creates `private_data/records.csv` from the included dataset. The server is bound to the local computer; no deployment is necessary.

To stop the application, press `Ctrl + C` in the terminal.

## Usage

1. Launch BP Journal to view the included readings and dashboard.
2. Use **Add New Reading** to enter a measurement and confirm the values before saving.
3. Use **Import Records** to load a compatible CSV. Import replaces the local working dataset, so export a backup first.
4. Use **Filter Records** to view all, dated or undated readings.
5. Review the statistical summary, trend charts and measurement history.
6. Use **Download Displayed Records** to export the selected readings as CSV, or **Download PDF Report** to create a consultation report.

## Dataset

The included [data.csv](data.csv) contains 40 readings manually retrieved from the memory of the AccuSure AS Series monitor on 17 December 2026. The original readings are preserved in newest-to-oldest order, with ID 0 representing the latest stored measurement.

| Column       | Description                | Format / unit       |
| ------------ | -------------------------- | ------------------- |
| `reading_id` | Record identifier          | Integer, unique     |
| `date`       | Measurement date, if known | YYYY-MM-DD          |
| `time`       | Measurement time, if known | HH:MM:SS (or HH:MM) |
| `systolic`   | Systolic blood pressure    | mmHg                |
| `diastolic`  | Diastolic blood pressure   | mmHg                |
| `pulse`      | Pulse rate                 | bpm                 |

The original measurement dates and times for the included readings could not be verified. These fields are intentionally blank. The data retrieval date is not substituted for the measurement dates, and no synthetic timestamps have been added.

## Actual Output

The following results were observed when running BP Journal locally with the original 40-record dataset.

| Measurement      | Average | Minimum | Maximum |
| ---------------- | -------:| -------:| -------:|
| Systolic (mmHg)  | 134.2   | 117     | 160     |
| Diastolic (mmHg) | 85.0    | 75      | 94      |
| Pulse (bpm)      | 70.8    | 61      | 90      |

- Total valid readings displayed: **40**
- Dated readings: **0**
- Undated readings: **40**
- Available outputs: summary statistics, two interactive trend charts, measurement history, CSV exports and a downloadable PDF consultation report.

These results describe the recorded dataset only. They are not a diagnosis, clinical assessment or recommendation about treatment.

## Project Structure

```text
BP-Journal/
├── app.py                    # Streamlit interface and user interactions
├── data_manager.py           # CSV storage, validation, filtering and statistics
├── report_generator.py       # PDF report generation
├── data.csv                  # Original fieldwork dataset
├── requirements.txt          # Python dependencies
├── research.md               # Problem research and existing solutions
├── fieldwork.md              # Fieldwork observations and data methodology
├── assets/                   # Application logos and favicon
├── screenshots/              # Application screenshots
├── evidence/                 # Timestamped photos and device documentation
├── private_data/             # Local working records, generated at runtime and ignored
├── .gitignore
└── README.md
```

## Testing and Verification

Basic application functionality was manually checked on Windows 11 with Python 3.12. The dashboard loaded all 40 original readings and displayed the summary values shown above. The application also exposes controls for testing manual entry, persistence, CSV import and export, date filtering and PDF download.

The original dataset must not be overwritten with synthetic records during testing. Invalid-row and other destructive import tests should be performed using a disposable working dataset or backed-up local records.

## Limitations and Known Issues

- **Sequence-based charts:** Equal spacing between plotted points does not imply equal time intervals. The charts follow record IDs, not necessarily true measurement chronology after importing or adding older readings.
- **Manual transcription:** The application cannot independently verify that a reading was copied correctly from the monitor. Valid-looking values can still be wrong.
- **Validation scope:** Numeric checks and device-range warnings are not clinical validation. Invalid or missing date values can be excluded from date-based calculations; a parseable date is not proof that it is accurate.
- **Device specificity:** Technical warning ranges are based on the AccuSure AS manual and may not match other monitors. Flagged readings are not automatically discarded.
- **Import behavior:** CSV import replaces the working dataset rather than merging it automatically. Back up existing records before importing.
- **Local storage:** Records are stored as local CSV files, not encrypted by the application. There is no automatic backup, multi-user access control or cloud synchronization.
- **Medical scope:** The tool cannot determine whether treatment is effective, diagnose hypertension or recommend medication changes.

## Privacy and Safety

The included assignment dataset is separate from the runtime working file. The `private_data/` directory is ignored by Git to reduce the risk of accidentally committing newly entered health information. Generated reports and exported CSV files should be kept private and shared only with appropriate consent.

**Medical disclaimer:** BP Journal is a record management and descriptive analytics tool for consultation support. It does not provide medical diagnoses, treatment recommendations or medical advice. Medical interpretation and treatment decisions remain the responsibility of qualified healthcare professionals.



## Project Documentation

| Resource                                   | Description                                                            |
| ------------------------------------------ | ---------------------------------------------------------------------- |
| [Research](research.md)                    | Problem statement, existing solutions, comparison and references       |
| [Fieldwork](fieldwork.md)                  | Device inspection, beneficiary conversation and collection methodology |
| [Raw dataset](data.csv)                    | 40 manually collected readings                                         |
| [Device and fieldwork evidence](evidence/) | Supporting device documentation and timestamped photographs            |

---

## Demonstration

Watch the three-minute demonstration of BP Journal, showcasing
its interactive dashboard, record management, data validation
and PDF report generation.

[![BP Journal Demonstration](screenshots/dashboard.png)](https://drive.google.com/drive/folders/1GY3gDOkA5anXQYJZJVsO0pivGv2X4mvA?usp=sharing)

**[▶ Watch Full Demonstration](https://drive.google.com/drive/folders/1GY3gDOkA5anXQYJZJVsO0pivGv2X4mvA?usp=sharing)**

Duration: 3 minutes

---

## License

The source code of BP Journal is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

Personal health records, fieldwork evidence and third-party device
documentation are not covered by this license.

---

<p align="center">
  <strong>BP Journal</strong><br>
  Preserve the readings. Understand the records. Share the history.
</p>
