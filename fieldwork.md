# BP Journal - Fieldwork

## 1. Device Information

The device used for collecting blood pressure and pulse measurements is an AccuSure AS Series automatic digital blood pressure monitor intended for home use.

| Parameter               | Specification                                        |
| ----------------------- | ---------------------------------------------------- |
| Brand                   | AccuSure                                             |
| Model                   | AS Series                                            |
| Device type             | Upper-arm digital blood pressure monitor             |
| Measurement method      | Oscillometric method                                 |
| Measurements            | Systolic pressure, diastolic pressure and pulse rate |
| Memory capacity         | 60 readings                                          |
| Blood pressure range    | 30-280 mmHg                                          |
| Pulse range             | 40-180 bpm                                           |
| Blood pressure accuracy | ±3 mmHg (manufacturer-stated)                        |
| Pulse accuracy          | ±5% of the reading (manufacturer-stated)             |
| Memory retrieval        | MEM and SET buttons                                  |
| Bluetooth connectivity  | Not supported                                        |
| USB functionality       | Power supply                                         |

---
## 2. Device Limitations

- The device can store a maximum of 60 measurements.
- The oldest measurement is automatically deleted when the memory capacity is exceeded.
- Historical measurements must be retrieved manually using the device buttons.
- No digital data export or synchronization functionality is available.
- The device does not provide consolidated historical graphs or downloadable consultation reports in its documented functionality.

---
## 3. Source of Device Information

The device specifications and limitations were obtained directly from the original product packaging and the AccuSure AS Series user manual.

Relevant sections of the user manual:

- Page 1: Product introduction and features.
- Page 2: Power supply and device settings.
- Page 5: Measurement display and automatic storage.
- Page 6: Memory retrieval and storage limitations.
- Page 13: Technical specifications.

---

## 4. Supporting Device Documentation

The original product packaging and user manual were reviewed to verify the device specifications, measurement capabilities and memory limitations.

### 4.1 Product Packaging

[AccuSure AS - Product Packaging](evidence/AccuSure-AS-Box.pdf)

The packaging provides information about the device model, measurement ranges, memory capacity, accuracy and technical specifications.

### 4.2 User Manual

[AccuSure AS - User Manual](evidence/AccuSure-AS-User-Manual.pdf)

The user manual describes the measurement procedure, memory retrieval process, technical specifications and operating limitations.

Page 6 of the user manual confirms that the device stores up to 60 measurements and automatically deletes the oldest stored measurement when its memory capacity is exceeded.

---

## 5. Photographic Evidence

The following photographs were captured at home on 17 December 2026 while retrieving the two latest stored measurements from the blood pressure monitor.

### 5.1 Latest Stored Measurement

![Latest stored measurement](evidence/fieldwork-01.jpg)

| Parameter | Details |
|---|---|
| Photograph date | 17 December 2026 |
| Photograph time | 19:51:29 IST |
| Systolic pressure | 125 mmHg |
| Diastolic pressure | 77 mmHg |
| Pulse rate | 65 bpm |

### 5.2 Previous Stored Measurement

![Previous stored measurement](evidence/fieldwork-02.jpg)

| Parameter | Details |
|---|---|
| Photograph date | 17 December 2026 |
| Photograph time | 19:51:23 IST |
| Systolic pressure | 137 mmHg |
| Diastolic pressure | 75 mmHg |
| Pulse rate | 80 bpm |

### 5.3 Observation

The photographs demonstrate the manual retrieval of individual stored measurements using the blood pressure monitor.

Although the device provides access to recent measurements, its limited memory capacity makes long-term record management difficult.

BP Journal aims to address this limitation through persistent record storage, historical analysis, data visualization and consolidated PDF reporting.

**Note:** The timestamps indicate when the photographs were captured and do not necessarily represent the original measurement times.

---

## 6. Fieldwork Session

| Parameter | Details |
|---|---|
| Date | 17 December 2026 |
| Location | Home |
| Duration | More than 20 minutes |
| Participant | Father |
| Participant role | Home blood pressure monitor user |
| Method | Direct observation, device inspection and personal conversation |

The fieldwork involved inspecting the blood pressure monitor, retrieving stored measurements, reviewing the device documentation and discussing the existing record-keeping process with the intended user.

---

## 7. Conversation with the Beneficiary

### 7.1 Long-Term Record Maintenance

My father explained that he does not maintain a dedicated record beyond the monitor's 60-reading memory capacity. He takes photographs of measurements and stores them in his phone gallery. However, when phone storage becomes limited, older photographs may be deleted, resulting in the loss of historical measurements.

### 7.2 Difficulty During Medical Consultations

When the doctor requests previous blood pressure readings, my father has to search through his phone gallery and open multiple photographs individually. This makes retrieving and reviewing historical measurements inconvenient for both him and the doctor.

### 7.3 Importance of Historical Measurements

My father explained that maintaining historical blood pressure records would be useful during regular medical consultations. A consolidated measurement history could help his doctor review changes over time and make better-informed clinical decisions, including whether existing medication needs to be reassessed.

BP Journal will only present recorded measurements and descriptive statistics. All medical interpretations and treatment decisions remain the responsibility of the doctor.

---

## 8. Surprising Observation

Initially, I considered the limited memory capacity of the blood pressure monitor to be the primary problem.

However, the conversation revealed that even the alternative method of preserving measurements through photographs is unreliable in the long term. Older photographs may be deleted when phone storage becomes limited, resulting in the loss of historical records.

This highlighted the need for a dedicated, structured record management system rather than simply another visualization tool.

---

## 9. Impact of Fieldwork on the Proposed Solution

The fieldwork findings helped identify the following functional requirements for BP Journal.

| Fieldwork Finding | Proposed Solution |
|---|---|
| Limited device memory of 60 readings | Persistent long-term record storage |
| Historical photographs may be deleted | Structured digital measurement records |
| Difficulty locating older measurements | Chronological records and date filtering |
| Multiple photographs must be reviewed individually | Consolidated measurement history |
| Difficulty understanding long-term changes | Statistical summaries and trend visualization |
| Inconvenient presentation during consultations | Downloadable PDF reports |
| No documented automatic data export | Manual reading entry and CSV import |

The findings established that BP Journal should focus on reliable record preservation, convenient retrieval, descriptive analytics and simplified reporting for medical consultations.

---

## 10. Data Collection Methodology

### 10.1 Collection Details

| Parameter | Details |
|---|---|
| Data source | AccuSure AS digital blood pressure monitor |
| Collection date | 17 December 2026 |
| Collection location | Home |
| Collection method | Manual retrieval and transcription |
| Total collected readings | 41 |
| Readings included in dataset | 40 |
| Reading order | Newest to oldest |
| Dataset format | CSV |
| Dataset file | [data.csv](data.csv) |

### 10.2 Collection Process

- Retrieved historical measurements using the memory function of the blood pressure monitor.
- Manually recorded the systolic pressure, diastolic pressure and pulse rate.
- Preserved the original sequence of measurements.
- Selected the latest 40 readings for the project dataset.
- Organized the measurements into a structured CSV file.

### 10.3 Dataset Structure

| Column | Description | Format / Unit |
|---|---|---|
| reading_id | Original measurement sequence | Integer |
| date | Date of measurement, if known | YYYY-MM-DD |
| time | Time of measurement, if known | HH:MM:SS |
| systolic | Systolic blood pressure | mmHg |
| diastolic | Diastolic blood pressure | mmHg |
| pulse | Pulse rate | bpm |

### 10.4 Data Limitations

- The dataset contains manually retrieved home blood pressure measurements.
- Exact measurement dates and times have not been verified.
- Missing timestamps are left blank rather than replaced with estimated values.
- Measurement sequence is preserved through the reading_id column.
- Date-based analysis requires records with verified measurement dates.
- The dataset is intended for software development and descriptive analytics, not medical diagnosis.

---