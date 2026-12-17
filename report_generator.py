"""Build a printable, non-diagnostic PDF from the selected valid records."""
from datetime import datetime
from io import BytesIO
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle,
    LongTable, PageBreak,
)

ASSETS = Path(__file__).resolve().parent / "assets"
MEASUREMENTS = ["systolic", "diastolic", "pulse"]


def _table_style():
    return TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#343434")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F3F3F3")]),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
    ])


def _chart(records, columns, ylabel):
    ordered = records.sort_values("reading_id", ascending=False)
    sequence = range(1, len(ordered) + 1)
    figure = Figure(figsize=(7.1, 2.05), layout="constrained")
    axis = figure.subplots()
    labels = {"systolic": "Systolic", "diastolic": "Diastolic", "pulse": "Pulse"}
    for column in columns:
        axis.plot(sequence, ordered[column], marker="o", markersize=2.8,
                  linewidth=1.3, label=labels[column])
    axis.set_xlabel("Record sequence (not elapsed time)", fontsize=9)
    axis.set_ylabel(ylabel, fontsize=9)
    axis.tick_params(labelsize=8)
    axis.grid(alpha=0.2)
    if len(columns) > 1:
        axis.legend(fontsize=8, loc="best")
    stream = BytesIO()
    figure.savefig(stream, format="png", dpi=150)
    stream.seek(0)
    return Image(stream, width=174 * mm, height=50.2 * mm)


def _footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawString(18 * mm, 12 * mm, "BP Journal | Private consultation record")
    canvas.drawRightString(A4[0] - 18 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


def generate_pdf(df, scope="All readings", invalid_count=0, range_warning_count=0):
    """Return PDF bytes for the displayed valid dataset; no file is written."""
    if df.empty:
        raise ValueError("No valid records to report.")
    records = df.copy()
    dates = pd.to_datetime(records["date"], format="%Y-%m-%d", errors="coerce")
    dated_count = int(dates.notna().sum())
    undated_count = len(records) - dated_count
    date_range = (f"{dates.min():%d %b %Y} to {dates.max():%d %b %Y}"
                  if dated_count else "Unavailable (measurement dates unknown)")
    stats = records[MEASUREMENTS].agg(["mean", "min", "max"])
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=18 * mm,
                            rightMargin=18 * mm, topMargin=16 * mm,
                            bottomMargin=20 * mm, title="BP Journal - Consultation Report")
    styles = getSampleStyleSheet()
    normal = styles["BodyText"]
    small = styles["BodyText"].clone("ReportSmall")
    small.fontSize = 9
    small.leading = 12
    story = []
    logo = ASSETS / "favicon.png"
    title_style = styles["Title"].clone("ReportTitle")
    title_style.alignment = 0
    title = Paragraph("BP Journal", title_style)
    if logo.is_file():
        header = Table([[Image(str(logo), width=13*mm, height=13*mm), title]],
                       colWidths=[17*mm, 145*mm], hAlign="LEFT")
        header.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                    ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
        story.append(header)
    else:
        story.append(title)
    story += [Paragraph("Home blood pressure consultation report", styles["Heading2"]),
              Paragraph(f"Generated: {datetime.now():%d %b %Y, %H:%M} (local time)", small),
              Paragraph(f"Scope: {scope}", normal),
              Paragraph(f"Included readings: {len(records)} | Dated: {dated_count} | Undated: {undated_count}", normal),
              Paragraph(f"Known measurement date range: {date_range}", normal),
              Paragraph(f"Malformed records excluded from working dataset analysis: {invalid_count}. "
                        f"Included records outside documented AccuSure AS measurement limits: {range_warning_count}.", small),
              Spacer(1, 3*mm), Paragraph("Statistical summary", styles["Heading2"])]
    rows = [["Statistic", "Systolic (mmHg)", "Diastolic (mmHg)", "Pulse (bpm)"]]
    for key, label in [("mean", "Average"), ("min", "Minimum"), ("max", "Maximum")]:
        rows.append([label] + [f"{stats.loc[key, col]:.1f}" if key == "mean" else f"{stats.loc[key, col]:.0f}" for col in MEASUREMENTS])
    summary = Table(rows, colWidths=[36*mm, 47*mm, 49*mm, 42*mm])
    summary.setStyle(_table_style())
    story += [summary, Paragraph("Blood pressure trends", styles["Heading2"]),
              _chart(records, ["systolic", "diastolic"], "BP (mmHg)"),
              Paragraph("Pulse trends", styles["Heading2"]),
              _chart(records, ["pulse"], "Pulse (bpm)"),
              Paragraph("Charts follow stored record order. Equal spacing does not indicate equal time intervals. "
                        "This report presents recorded values and descriptive statistics only; it is not a diagnosis, "
                        "treatment recommendation or substitute for professional medical care.", small),
              PageBreak(), Paragraph("Measurement history", styles["Heading1"]),
              Paragraph("Records are shown in stored sequence (lower IDs first). Unknown dates and times are not estimated.", small)]
    table_rows = [["ID", "Date", "Time", "SYS (mmHg)", "DIA (mmHg)", "Pulse (bpm)"]]
    for record in records.sort_values("reading_id").itertuples(index=False):
        date = pd.to_datetime(record.date, format="%Y-%m-%d", errors="coerce")
        date_text = date.strftime("%Y-%m-%d") if pd.notna(date) else "Unknown"
        time_text = str(record.time).strip() if pd.notna(record.time) else ""
        # Avoid reporting malformed time strings as actual measurement times.
        try:
            if len(time_text) == 5:
                datetime.strptime(time_text, "%H:%M")
            else:
                datetime.strptime(time_text, "%H:%M:%S")
        except ValueError:
            time_text = "Unknown"
        table_rows.append([str(record.reading_id), date_text, time_text,
                           str(record.systolic), str(record.diastolic), str(record.pulse)])
    history = LongTable(table_rows, colWidths=[15*mm, 36*mm, 28*mm, 32*mm, 32*mm, 31*mm], repeatRows=1)
    history.setStyle(_table_style())
    story.append(history)
    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buffer.getvalue()
