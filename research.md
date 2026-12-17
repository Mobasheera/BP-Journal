# BP Journal - Research

## 1. Problem Statement

- My father regularly measures his blood pressure and pulse using a digital blood pressure monitor at home.
- The monitor stores only the latest 30 readings, making older measurements inaccessible through the device.
- He takes photographs of individual readings, but does not maintain a structured long-term record.
- Retrieving, comparing and presenting historical measurements during medical consultations can be inconvenient.
- A simple tool is needed to organize these readings, visualize historical trends and generate consolidated reports for medical consultations.

---
## 2. Target Users

### Primary Beneficiary

- Relationship: Father
- Role: Home blood pressure monitor user
- Location: Home
- Requirement: A convenient way to maintain and retrieve long-term blood pressure and pulse records.

### Secondary Beneficiary

- Role: Consulting doctor
- Requirement: A consolidated report of historical blood pressure and pulse measurements that can be reviewed during consultations.

---
## 3. Proposed Solution

BP Journal is an offline, Python-based application for recording, organizing, analyzing and visualizing home blood pressure and pulse measurements.

The application will support manual reading entry, CSV import, data validation, historical records, statistical summaries, trend visualization and downloadable PDF reports.

The application is intended for record management and descriptive analytics. It will not provide medical diagnoses, treatment recommendations or medical advice.

---

## 4. Existing Solutions

### 4.1 Microsoft Excel

Microsoft Excel allows users to maintain structured blood pressure records, perform calculations and create charts.

Limitations for the intended user:

- Requires manual entry and spreadsheet management.
    
- Statistical summaries and charts require additional configuration.
    
- Does not provide a dedicated blood pressure management interface.
    
- Preparing a consolidated consultation report requires additional manual effort.
    

### 4.2 Blood Pressure Diary by MedM

MedM provides a dedicated application for recording blood pressure measurements, reviewing historical trends and exporting health data.

Limitations for the intended use case:

- PDF and XLSX report generation requires Premium membership.
    
- Exporting these reports requires a registered MedM account.
    
- The application is not specifically customized for the existing spreadsheet-based workflow.
    
