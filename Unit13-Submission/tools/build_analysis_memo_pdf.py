from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Analysis-Memo-13.pdf"


def build() -> None:
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="MemoTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=19,
        leading=21,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#183b56"),
        spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="MemoSub",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#36566f"),
        spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=13,
        textColor=colors.HexColor("#174a6e"),
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="BodyMemo",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=8.35,
        leading=10.4,
        spaceAfter=4,
        alignment=0,
    ))
    styles.add(ParagraphStyle(
        name="Source",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=7,
        leading=8.2,
        textColor=colors.HexColor("#454545"),
        spaceBefore=4,
    ))

    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=letter,
        rightMargin=0.62 * inch,
        leftMargin=0.62 * inch,
        topMargin=0.48 * inch,
        bottomMargin=0.48 * inch,
        title="Analysis Memo 13: Operational Evidence and Investigation",
        author="CPS 5981 Unit 13",
    )
    story = [
        Paragraph("Analysis Memo 13", styles["MemoTitle"]),
        Paragraph(
            "Operational Evidence and Investigation<br/>"
            "CPS 5981&nbsp;&nbsp;|&nbsp;&nbsp;Unit 13&nbsp;&nbsp;|&nbsp;&nbsp;Evidence-first logging",
            styles["MemoSub"],
        ),
        Spacer(1, 2),
        Paragraph("Purpose and investigative premise", styles["Section"]),
        Paragraph(
            "Debugging generally starts with an honest mistake and trusts available telemetry; "
            "an investigation must consider that an adversary may suppress, alter, or delete it. "
            "The Unit 13 lecture and white paper therefore treat logs as evidence only when they "
            "were designed in advance to be complete enough, correlated, and protected against "
            "the privileges of the compromised workload. A plausible narrative is not proof.",
            styles["BodyMemo"],
        ),
        Paragraph(
            "Useful audit events answer five questions: <b>who</b> acted, <b>what</b> happened, "
            "<b>when</b>, <b>from where</b>, and <b>to what effect</b>. The local standard requires "
            "one structured JSON event per action with ts, corr_id, actor, action, src_ip, target, "
            "result, and auth_kid; free-text-only records are insufficient.",
            styles["BodyMemo"],
        ),
        Paragraph("Correlation and the limits of the sample", styles["Section"]),
        Paragraph(
            "An edge request must accept a supplied correlation identifier or generate one, "
            "propagate it on every service call, and log it at each hop. Local tests cover inbound "
            "ID acceptance and outbound propagation. Five sample events link gateway, auth, orders, "
            "payments, and database under 8f2c1a; required fields and the shared identifier are "
            "tested. This is a <b>simulated JSONL scenario</b>, not a production request. Its "
            "timestamps are scenario data, and the database event records neither commit status "
            "nor affected-row count. It shows a traceable attempt, not proven data loss.",
            styles["BodyMemo"],
        ),
        Paragraph("Integrity, privacy, and custody", styles["Section"]),
        Paragraph(
            "Centralization improves availability, not integrity. The application's write identity "
            "must not edit or delete the audit sink; pipeline writers and sink administrators "
            "should be separate. A local SHA-256 hash chain was generated for five simulated events "
            "and a modified copy was rejected. This verifies tamper detection in the demonstration, "
            "but does <b>not</b> enforce append-only storage, protect a trusted hash anchor, prove IAM "
            "separation, or replace an independently administered WORM sink. The custody note records "
            "these limits; the manifest hashes packet copies, not the truth of their contents.",
            styles["BodyMemo"],
        ),
        Paragraph(
            "The standard minimizes secrets, payment data, and personal data at source and defines "
            "retention by log class. Those are security controls: excess collection enlarges the "
            "breach surface, while insufficient coverage makes investigations fail. The actual "
            "ShipShield scan is unavailable, so no claim of secret/PII clearance is made.",
            styles["BodyMemo"],
        ),
        PageBreak(),
        Paragraph("Detection as code and observed verification", styles["Section"]),
        Paragraph(
            "The versioned rule matches orders.delete when actor begins svc-, with MITRE ATT&amp;CK "
            "references T1565.001 and T1070. The labelled input contains one true positive and one "
            "benign read-event look-alike. Local replay observed exactly one match: the true positive "
            "fired and the benign event did not. Eleven unit tests passed, including correlation "
            "propagation, five-hop structure, detection selectors, and chain-tamper/reordering checks. "
            "Both hosted GitHub Actions runs succeeded: "
            "<link href='https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48434542782'>"
            "push run</link> and "
            "<link href='https://github.com/balouchn/gaaic-unit13-evidence/actions/runs/48434707535'>"
            "PR run</link>. The job verified tests, event replay, the hash chain, and the evidence manifest.",
            styles["BodyMemo"],
        ),
        Paragraph("External verification and cloud comparison", styles["Section"]),
        Paragraph(
            "No ShipShield verdict or CTOScore assessment was exported. The rubric's ShipShield URL "
            "failed to load from this environment; the CTOScore website/help pages were reachable, "
            "but the assessment application showed no authenticated workspace or results. There are "
            "no actual ShipShield findings or CTOScore Security/Governance scores to compare; demo "
            "numbers or configuration-based estimates would be fabricated.",
            styles["BodyMemo"],
        ),
        Paragraph(
            "No live cloud test was run: AWS CLI is absent, AWS identity/permissions could not be "
            "checked, and no Google Cloud account is available. The comparison documents AWS "
            "CloudTrail management/data events, GuardDuty, S3 Object Lock, and CloudWatch Logs "
            "alongside Google Cloud Audit Logs, Security Command Center/Event Threat Detection, "
            "Cloud Storage retention, and Cloud Logging. These are service equivalents, not "
            "observations. Findings and detection latency remain unmeasured; enabling data events, "
            "detectors, or immutable storage requires account access, permissions, and cost review.",
            styles["BodyMemo"],
        ),
        Paragraph("Findings and recommendations", styles["Section"]),
        Paragraph(
            "Local evidence demonstrates structured five-hop correlation, a tested one-match "
            "detection, and hash-chain tamper detection on a simulated sample. It does not demonstrate "
            "a live event, hosted CI until the run is checked, a WORM sink, cloud IAM policy, scan "
            "verdict, or measured governance-score improvement. The principal gaps are evidence "
            "provenance and external control verification, not more narrative.",
            styles["BodyMemo"],
        ),
        Paragraph(
            "Next: (1) use a dedicated test identity and disposable resource only after confirming "
            "authorization and cost; verify events in each cloud; (2) separate application write "
            "from log administration/deletion and validate effective policy; (3) obtain actual "
            "ShipShield and paired CTOScore exports; (4) add database transaction outcome and "
            "rows_affected; and (5) preserve run IDs, source, UTC collection time, and SHA-256 "
            "values for each actual artifact.",
            styles["BodyMemo"],
        ),
        Spacer(1, 5),
        Paragraph(
            "<b>Sources:</b> CPS 5981 Unit 13 lecture and lab (2026); K. O. Melie, "
            "<i>Operational Evidence and Investigation</i>, technical white paper (Dec. 2026); "
            "NIST SP 800-92, SP 800-61r3, SP 800-53 AU; OWASP Logging Cheat Sheet; MITRE ATT&amp;CK.",
            styles["Source"],
        ),
    ]

    def page_footer(canvas, _doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#ccd5dc"))
        canvas.line(0.62 * inch, 0.36 * inch, 7.88 * inch, 0.36 * inch)
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(colors.HexColor("#52636f"))
        canvas.drawString(0.62 * inch, 0.22 * inch, "CPS 5981 · Unit 13")
        canvas.drawRightString(7.88 * inch, 0.22 * inch, f"{_doc.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)


if __name__ == "__main__":
    build()
