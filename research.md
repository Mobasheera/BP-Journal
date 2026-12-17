# BP Journal - Research

## 1. Problem Statement

- My father regularly measures his blood pressure and pulse using a digital blood pressure monitor at home.
- The monitor stores only the latest 60 readings, making older measurements inaccessible through the device.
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
    

### 4.3 Feature Comparison

| Feature                             | Microsoft Excel | Blood Pressure Diary by MedM | BP Journal (Proposed) |
| ----------------------------------- | :-------------: | :--------------------------: | :-------------------: |
| Manual reading entry                |        ✅        |              ✅               |           ✅           |
| Long-term record storage            |        ✅        |              ✅               |           ✅           |
| Blood pressure and pulse tracking   |        ✅        |              ✅               |           ✅           |
| Dedicated blood pressure interface  |        ❌        |              ✅               |           ✅           |
| CSV data export                     |        ✅        |              ✅               |           ✅           |
| Automated statistical summaries     |       ⚠️        |              ✅               |           ✅           |
| Blood pressure trend visualization  |       ⚠️        |              ✅               |           ✅           |
| Pulse trend visualization           |       ⚠️        |              ✅               |           ✅           |
| Date range filtering                |        ✅        |              ✅               |           ✅           |
| Automated consultation PDF reports  |       ⚠️        |              ⚠️              |           ✅           |
| Free access to all planned features |       ⚠️        |              ❌               |           ✅           |
| Local data storage                  |        ✅        |              ✅               |           ✅           |
| Customizable source code            |        ❌        |              ❌               |           ✅           |

**Legend:**
- ✅ Fully supported
- ⚠️ Partially supported, requires manual configuration or paid access
- ❌ Not supported
- Not verified: Insufficient information in the available documentation

**Note:** BP Journal features represent the proposed implementation.

### 4.4 Identified Gap 

The proposed solution focuses on combining structured blood pressure record management, automated statistical analysis, visualizations and PDF reporting into a simple local application without requiring an account or subscription.



---

## 5. Research Sources

### 5.1 American Heart Association - Home Blood Pressure Monitoring

Source: [https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home)

- Maintaining a history of home blood pressure measurements provides more context than an individual reading.
    
- Organized measurement records can support discussions with healthcare professionals.
    
- Home monitoring supports medical consultations but does not replace professional medical care.
    

### 5.2 Microsoft Support - Create a Chart from Start to Finish

Source: [https://support.microsoft.com/en-us/excel/get-started/create-a-chart-from-start-to-finish](https://support.microsoft.com/en-us/excel/get-started/create-a-chart-from-start-to-finish)

- Excel supports visualization of structured data through different chart types.
    
- Users need to select appropriate data and configure charts according to their requirements.
    
- A dedicated application could automate this process for blood pressure records.
    

### 5.3 MedM - Frequently Asked Questions

Source: [https://www.medm.com/faq.html](https://www.medm.com/faq.html)

- MedM supports digital health record management and data export.
    
- PDF and XLSX report exports require a registered account and Premium membership.
    
- BP Journal aims to provide local report generation without these requirements.

---