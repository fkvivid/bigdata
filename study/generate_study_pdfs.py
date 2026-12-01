#!/usr/bin/env python3
"""Generate ultimate self-contained study PDFs for CS522 Big Data lessons."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT_DIR = Path(__file__).resolve().parent


def make_styles():
    base = getSampleStyleSheet()
    styles = {
        "cover_title": ParagraphStyle(
            "cover_title",
            parent=base["Title"],
            fontSize=22,
            leading=26,
            spaceAfter=8,
            textColor=colors.HexColor("#0B1F3A"),
            alignment=TA_CENTER,
        ),
        "cover_sub": ParagraphStyle(
            "cover_sub",
            parent=base["Normal"],
            fontSize=12,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#334155"),
            spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontSize=16,
            leading=20,
            spaceBefore=16,
            spaceAfter=8,
            textColor=colors.HexColor("#0B1F3A"),
            borderPadding=3,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontSize=13,
            leading=16,
            spaceBefore=12,
            spaceAfter=6,
            textColor=colors.HexColor("#1E3A5F"),
        ),
        "h3": ParagraphStyle(
            "h3",
            parent=base["Heading3"],
            fontSize=11,
            leading=14,
            spaceBefore=8,
            spaceAfter=4,
            textColor=colors.HexColor("#1E40AF"),
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["Normal"],
            fontSize=10,
            leading=14,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            parent=base["Normal"],
            fontSize=10,
            leading=13,
            leftIndent=12,
            spaceAfter=3,
        ),
        "callout": ParagraphStyle(
            "callout",
            parent=base["Normal"],
            fontSize=10,
            leading=13,
            backColor=colors.HexColor("#EEF4FF"),
            borderPadding=8,
            spaceBefore=6,
            spaceAfter=8,
            leftIndent=4,
            rightIndent=4,
        ),
        "exam": ParagraphStyle(
            "exam",
            parent=base["Normal"],
            fontSize=10,
            leading=13,
            backColor=colors.HexColor("#FFF7ED"),
            borderPadding=8,
            spaceBefore=6,
            spaceAfter=8,
        ),
        "code": ParagraphStyle(
            "code",
            fontName="Courier",
            fontSize=8.5,
            leading=11,
            backColor=colors.HexColor("#F1F5F9"),
            leftIndent=6,
            rightIndent=6,
            spaceBefore=4,
            spaceAfter=8,
        ),
        "footer": ParagraphStyle(
            "footer",
            parent=base["Normal"],
            fontSize=8,
            textColor=colors.grey,
            alignment=TA_CENTER,
        ),
        "toc": ParagraphStyle(
            "toc",
            parent=base["Normal"],
            fontSize=11,
            leading=16,
            leftIndent=20,
            spaceAfter=2,
        ),
    }
    return styles


def bullets(items, styles):
    flow = []
    for item in items:
        flow.append(Paragraph(f"• {item}", styles["bullet"]))
    return flow


def code_block(text, styles):
    return Preformatted(text.strip("\n"), styles["code"])


def callout(text, styles, kind="key"):
    style = styles["exam"] if kind == "exam" else styles["callout"]
    prefix = "<b>Exam tip:</b> " if kind == "exam" else "<b>Must know:</b> "
    return Paragraph(prefix + text, style)


def simple_table(rows, col_widths=None):
    t = Table(rows, colWidths=col_widths, hAlign="LEFT")
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0B1F3A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [colors.HexColor("#F8FAFC"), colors.white],
                ),
            ]
        )
    )
    return t


def add_header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(0.75 * inch, 0.5 * inch, "CS522 Big Data — Ultimate Study Guide")
    canvas.drawRightString(letter[0] - 0.75 * inch, 0.5 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf(filename, title, subtitle, story_builder):
    path = OUT_DIR / filename
    doc = SimpleDocTemplate(
        str(path),
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
        title=title,
        author="CS522 Study Guide",
    )
    styles = make_styles()
    story = [
        Spacer(1, 1.2 * inch),
        Paragraph(title, styles["cover_title"]),
        Paragraph(subtitle, styles["cover_sub"]),
        Paragraph(
            "Self-contained study guide — reading this document alone is enough to master the lesson.",
            styles["cover_sub"],
        ),
        Paragraph("CS522: Big Data · Premchand Nair", styles["cover_sub"]),
        Spacer(1, 0.3 * inch),
        Paragraph(
            "<i>Personal study notes derived from course slides. For enrolled student use only.</i>",
            styles["cover_sub"],
        ),
        PageBreak(),
    ]
    story.extend(story_builder(styles))
    doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
    print(f"Wrote {path}")
    return path


# ---------------------------------------------------------------------------
# LESSON 1
# ---------------------------------------------------------------------------
def lesson1(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. Big Data fundamentals & the 4 V’s",
        "2. Data scale & real-world sources",
        "3. Google’s design ideas (scale-out, move compute to data)",
        "4. Failure math & DFS motivation",
        "5. Hadoop 1.x overview",
        "6. HDFS architecture (NameNode, DataNode, blocks, replication)",
        "7. Input-splits vs blocks; read path",
        "8. Worked problems with full solutions",
        "9. Self-check quiz (with answers)",
        "10. One-page cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    # 1
    s.append(Paragraph("1. What is Big Data?", styles["h1"]))
    s.append(
        Paragraph(
            "Big Data is not just “a lot of data.” It is data whose <b>volume, velocity, variety, "
            "and veracity</b> overwhelm traditional single-machine databases and analytics tools. "
            "Most of today’s data is <b>unstructured</b> (logs, text, images, clickstreams) rather "
            "than neatly structured rows in a relational table. The goal of Big Data analytics is "
            "to turn that flood of digital data into usable insight.",
            styles["body"],
        )
    )
    s.append(Paragraph("The 4 V’s (fundamental characteristics)", styles["h2"]))
    s.append(
        simple_table(
            [
                ["V", "Meaning", "Business value"],
                [
                    "Volume",
                    "Huge amount of data (TB–PB+)",
                    "Richer historical / integrated customer view → better decisions",
                ],
                [
                    "Velocity",
                    "Speed of arrival & processing",
                    "Faster ingest/query → timely CRM and ops decisions",
                ],
                [
                    "Variety",
                    "Many formats & sources",
                    "Multifaceted view (CRM + social + call logs) → personalization",
                ],
                [
                    "Veracity",
                    "Truthfulness / quality",
                    "Data must be clean, consistent, current — volume alone ≠ accuracy",
                ],
            ],
            col_widths=[0.9 * inch, 2.2 * inch, 3.5 * inch],
        )
    )
    s.append(Spacer(1, 8))
    s.append(
        callout(
            "Always list Volume, Velocity, Variety, Veracity — and be ready to explain the "
            "<i>value</i> of each, not only the definition.",
            styles,
            "exam",
        )
    )

    # 2
    s.append(Paragraph("2. Measuring data & growth", styles["h1"]))
    s.append(
        Paragraph(
            "Binary scale uses powers of 1024 (2<sup>10</sup>). Memorize the ladder and at least "
            "one concrete intuition per unit:",
            styles["body"],
        )
    )
    s.append(
        simple_table(
            [
                ["Unit", "Equals", "Intuition"],
                ["Bit", "1/8 byte", "Smallest unit of information"],
                ["Byte", "8 bits", "One character, e.g. “A”"],
                ["KB", "1,024 B", "~14-line email"],
                ["MB", "1,024 KB", "~one novel"],
                ["GB", "1,024 MB", "~300 MP3s / ~40 min DVD video"],
                ["TB", "1,024 GB", "~30+ weeks high-quality audio"],
                ["PB", "1,024 TB", "Web in year 2000 ≈ 8 PB"],
                ["EB", "1,024 PB", "All info generated annually (old estimate)"],
                ["ZB", "1,024 EB", "IDC: 4.4 ZB (2013) → 44 ZB (2020) ≈ 10× in 7 years"],
                ["YB", "1,024 ZB", "Largest named SI binary unit in course"],
            ],
            col_widths=[0.7 * inch, 1.2 * inch, 4.7 * inch],
        )
    )
    s.append(Spacer(1, 8))
    s.append(Paragraph("Real sources (order-of-magnitude awareness)", styles["h2"]))
    s.extend(
        bullets(
            [
                "Facebook: ~7 petabytes / month",
                "NYSE: ~4–5 terabytes / day",
                "Ancestry.com: ~10 PB stored",
                "Internet Archive: ~18.5 PB",
                "Hadron Collider: ~30 PB / year",
            ],
            styles,
        )
    )
    s.append(
        Paragraph(
            "PB-scale datasets are becoming normal. Storage and processing capacity are "
            "constantly racing to keep up.",
            styles["body"],
        )
    )

    # 3
    s.append(Paragraph("3. Google’s two founding ideas", styles["h1"]))
    s.append(Paragraph("Idea 1 — Scale out, not up", styles["h2"]))
    s.append(
        Paragraph(
            "Prefer a <b>large number of cheap commodity servers</b> (scale-out) over a "
            "<b>small number of expensive high-end machines</b> (scale-up). Cost and "
            "scalability win. Consequence: with thousands of machines, <b>failures are "
            "unavoidable and must be designed for</b>, not treated as rare exceptions.",
            styles["body"],
        )
    )
    s.append(Paragraph("Idea 2 — Move processing to the data", styles["h2"]))
    s.append(
        Paragraph(
            "Co-locate CPU and disk. Run code on the node that already holds the data block "
            "(data locality). Shipping petabytes across the network is far more expensive than "
            "shipping small programs to the data. The <b>Distributed File System (DFS)</b> "
            "manages placement and access.",
            styles["body"],
        )
    )
    s.append(Paragraph("Sequential access over random seeks", styles["h2"]))
    s.append(
        Paragraph(
            "Data-intensive sets do not fit in RAM; they live on disk. Mechanical seek time "
            "dominates random I/O. Design computations to <b>scan sequentially</b> (high "
            "throughput streaming) rather than hop around with random access.",
            styles["body"],
        )
    )
    s.append(Paragraph("Desirable framework qualities", styles["h2"]))
    s.extend(
        bullets(
            [
                "<b>Seamless scalability:</b> algorithms remain correct as node count changes.",
                "<b>Information hiding:</b> framework hides cluster plumbing from developers.",
            ],
            styles,
        )
    )

    # 4
    s.append(Paragraph("4. Why a Distributed File System?", styles["h1"]))
    s.append(
        Paragraph(
            "Bottleneck for huge reads is usually <b>I/O bandwidth</b>, not disk capacity. "
            "DFS spreads one logical file across many machines so reads proceed in parallel. "
            "Physically many nodes; logically one filesystem.",
            styles["body"],
        )
    )
    s.append(
        callout(
            "1 machine × 4 drives × 100 MB/s → 400 MB/s. "
            "10 machines × 4 × 100 MB/s → 4000 MB/s. Reading 1 TB ≈ 41.7 min vs ≈ 4.2 min.",
            styles,
        )
    )

    # 5
    s.append(Paragraph("5. Hadoop 1.x at a glance", styles["h1"]))
    s.append(
        Paragraph(
            "<b>Hadoop</b> is a framework for distributed processing of large datasets across "
            "clusters of commodity computers using a simple programming model (<b>MapReduce</b>). "
            "Used by Google-scale companies (Yahoo, IBM, LinkedIn, Facebook, eBay, Amazon, …).",
            styles["body"],
        )
    )
    s.append(
        simple_table(
            [
                ["Layer", "Component", "Role"],
                ["Storage", "HDFS", "Store huge files with streaming access"],
                ["Processing", "MapReduce", "Analyze / transform data in parallel"],
                ["Master (compute)", "JobTracker", "Schedule MapReduce jobs (Hadoop 1.x only)"],
                ["Workers (compute)", "TaskTracker", "Run map/reduce tasks (Hadoop 1.x only)"],
            ],
            col_widths=[1.3 * inch, 1.4 * inch, 3.9 * inch],
        )
    )
    s.append(Spacer(1, 6))
    s.append(
        callout(
            "JobTracker / TaskTracker exist in Hadoop <b>1.x only</b>. Hadoop 2+ replaces them "
            "with YARN (ResourceManager / NodeManager). NameNode and DataNode remain.",
            styles,
            "exam",
        )
    )

    # 6
    s.append(Paragraph("6. HDFS — deep dive", styles["h1"]))
    s.append(
        Paragraph(
            "<b>HDFS</b> is a filesystem designed for storing <b>very large files</b> "
            "(TB–PB) with <b>streaming data access</b>, running on <b>commodity hardware</b>.",
            styles["body"],
        )
    )
    s.append(Paragraph("Properties", styles["h2"]))
    s.extend(
        bullets(
            [
                "Highly fault-tolerant via <b>block replication</b> across nodes/racks",
                "High throughput (Yahoo-scale: thousands of nodes)",
                "Write-once, read-many streaming pattern",
                "Optimized for reading entire datasets fast, not picking one record",
                "Built from commodity hardware",
            ],
            styles,
        )
    )
    s.append(Paragraph("When HDFS is a bad fit", styles["h2"]))
    s.extend(
        bullets(
            [
                "<b>Low-latency access:</b> HDFS trades latency for throughput.",
                "<b>Lots of small files:</b> NameNode keeps metadata in RAM (~150 bytes per "
                "file/dir/block). Millions of tiny files exhaust memory.",
                "<b>Multiple writers / arbitrary-offset edits:</b> classic HDFS assumes append/"
                "write-once semantics.",
            ],
            styles,
        )
    )
    s.append(Paragraph("NameNode (master)", styles["h2"]))
    s.extend(
        bullets(
            [
                "Manages filesystem namespace: tree + metadata for all files",
                "Tracks which blocks live on which DataNodes",
                "In Hadoop 1.x: <b>Single Point of Failure (SPoF)</b> — use expensive redundant "
                "hardware (RAID)",
                "Holds metadata in RAM for speed",
            ],
            styles,
        )
    )
    s.append(Paragraph("Secondary NameNode", styles["h2"]))
    s.append(
        Paragraph(
            "Periodically checkpoints NameNode’s in-memory state to disk (helps recover from "
            "crashes by merging edits). In Hadoop <b>1.x it does NOT automatically become the "
            "primary NameNode</b> on failure — despite the misleading name.",
            styles["body"],
        )
    )
    s.append(Paragraph("DataNode (slave)", styles["h2"]))
    s.extend(
        bullets(
            [
                "One per machine; stores actual block bytes",
                "Serves client read/write requests",
                "Heartbeats / reports block lists to NameNode periodically",
            ],
            styles,
        )
    )
    s.append(Paragraph("Blocks", styles["h2"]))
    s.extend(
        bullets(
            [
                "Files are split into large blocks (default often <b>128 MB</b>; classic slides "
                "also discuss 64 MB). Linux local FS default block is ~4–8 KB — HDFS blocks are "
                "orders of magnitude larger.",
                "A file smaller than one block uses only the bytes it needs (1 MB file does not "
                "waste 128 MB of physical storage).",
                "<b>Pros of large blocks:</b> amortize seek cost; transfer time ≫ seek time.",
                "<b>Cons:</b> fewer blocks ⇒ less parallel MapReduce work if data is not spread "
                "across enough nodes.",
            ],
            styles,
        )
    )
    s.append(Paragraph("Replication / rack awareness (concept)", styles["h2"]))
    s.append(
        Paragraph(
            "Each block is copied to multiple DataNodes (typical replication factor = 3), "
            "preferably across racks so a whole-rack failure does not lose data. Clients read "
            "from DataNodes directly — <b>data never streams through the NameNode</b>.",
            styles["body"],
        )
    )

    # 7
    s.append(Paragraph("7. Blocks vs Input-Splits", styles["h1"]))
    s.append(
        Paragraph(
            "Storage unit = <b>block</b>. Processing unit for MapReduce = <b>input-split</b>. "
            "A split is usually roughly one block, but may stretch slightly into the next block "
            "so a logical record is not cut in half.",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Example (course):</b> block size 64 KB, file 150 KB, 15 records of 10 KB each → "
            "3 blocks (0–63, 64–127, 128–149). Input-splits group complete records: "
            "records 0–6, 7–12, 13–14 — the first split may borrow the rest of a straddling "
            "record from block 2.",
            styles["body"],
        )
    )
    s.append(
        callout(
            "Number of map tasks ≈ number of input-splits. One Mapper object per split; "
            "map() is called once per record inside that split.",
            styles,
        )
    )

    # 8 worked problems
    s.append(Paragraph("8. Worked problems (full solutions)", styles["h1"]))
    s.append(Paragraph("Problem A — Failure rate of a cluster", styles["h2"]))
    s.append(
        Paragraph(
            "A 10,000-server cluster; each machine MTBF = 1000 days.",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Solution:</b> Expected failures per day ≈ N / MTBF = 10,000 / 1000 = "
            "<b>10 failures/day</b>. If MTBF were 10,000 days: 10,000 / 10,000 = "
            "<b>1 failure/day</b>. Even “reliable” hardware fails often at cluster scale — "
            "hence replication and automatic recovery.",
            styles["body"],
        )
    )
    s.append(Paragraph("Problem B — Parallel DFS read of 1 TB", styles["h2"]))
    s.append(
        Paragraph(
            "Each drive reads 100 MB/s. Machine has 4 drives. Compare 1 machine vs 10 machines.",
            styles["body"],
        )
    )
    s.append(code_block(
        """1 TB = 1,000,000 MB  (using decimal MB for course arithmetic)

1 machine bandwidth = 4 × 100 = 400 MB/s
Time = 1,000,000 / 400 = 2,500 s ≈ 41.67 minutes

10 machines bandwidth = 10 × 400 = 4,000 MB/s
Time = 1,000,000 / 4,000 = 250 s ≈ 4.17 minutes

Speedup ≈ 10×  (limited by aggregate I/O, not CPU)""",
        styles,
    ))

    # 9 quiz
    s.append(Paragraph("9. Self-check quiz", styles["h1"]))
    qs = [
        (
            "Q1. Name the 4 V’s and one value each provides.",
            "Volume (rich history), Velocity (timely decisions), Variety (full customer picture), "
            "Veracity (clean/current data for correct decisions).",
        ),
        (
            "Q2. Why scale-out instead of scale-up?",
            "Many cheap commodity servers are cheaper and more scalable than few elite machines; "
            "system must tolerate frequent failures.",
        ),
        (
            "Q3. Why move compute to data?",
            "Network transfer of huge datasets is expensive; running code where the block lives "
            "exploits locality.",
        ),
        (
            "Q4. Three situations where HDFS is unsuitable?",
            "Low-latency random reads; many small files; multiple writers / arbitrary edits.",
        ),
        (
            "Q5. Does Secondary NameNode take over if NameNode dies (Hadoop 1.x)?",
            "No. It checkpoints metadata; it is not a hot standby failover NameNode in 1.x.",
        ),
        (
            "Q6. Does file data pass through the NameNode on read?",
            "No. Client gets block locations from NameNode, then reads bytes directly from DataNodes.",
        ),
        (
            "Q7. Relationship between blocks and map tasks?",
            "Map tasks are driven by input-splits (≈ blocks, possibly adjusted for record boundaries).",
        ),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    # 10 cram
    s.append(Paragraph("10. One-page cram sheet — Lesson 1", styles["h1"]))
    s.extend(
        bullets(
            [
                "4 V’s: Volume, Velocity, Variety, Veracity (+ value of each).",
                "Scale-out commodity cluster; failures expected (≈ N/MTBF per day).",
                "Move processing to data; sequential scan ≫ random seek.",
                "Hadoop 1.x = HDFS + MapReduce (+ JobTracker/TaskTracker).",
                "HDFS: large files, streaming, WORM, commodity HW, replication.",
                "NameNode = metadata (SPoF in 1.x); DataNode = blocks; Secondary NN ≠ failover.",
                "Large blocks (e.g. 128 MB); small file still uses small disk space.",
                "Input-split ≈ processing unit; Mapper per split; map() per record.",
                "I/O parallelism is why DFS beats one fat machine for huge sequential reads.",
            ],
            styles,
        )
    )
    return s


# ---------------------------------------------------------------------------
# LESSON 2
# ---------------------------------------------------------------------------
def lesson2(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. MapReduce mental model",
        "2. Mappers, map tasks, and map()",
        "3. Shuffle & sort; partitioners",
        "4. Reducers and output",
        "5. WordCount (canonical algorithm)",
        "6. Hadoop vs Google MapReduce nuances",
        "7. Special cases (no reducer, identity, etc.)",
        "8. Combiners vs what’s coming next",
        "9. Appendix — YARN / Hadoop 2",
        "10. Self-check + cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. MapReduce mental model", styles["h1"]))
    s.append(
        Paragraph(
            "MapReduce = <b>divide-and-conquer</b> + <b>functional programming</b> "
            "(map then reduce). Basic data structure: <b>key–value pairs</b>. Types may be "
            "primitives or custom objects.",
            styles["body"],
        )
    )
    s.append(code_block(
        """Signatures (conceptual):
  map:    (k1, v1)      →  list[(k2, v2)]
  reduce: (k2, [v2])    →  list[(k3, v3)]

Pipeline:
  HDFS input → Map → Shuffle/Sort → Reduce → HDFS output
  Intermediate (map→reduce) pairs are TRANSIENT (not kept).
  Final reducer outputs are PERSISTENT on DFS.""",
        styles,
    ))
    s.append(
        callout(
            "Input lives on DFS. Final reducer outputs go back to DFS. Intermediate pairs "
            "are temporary.",
            styles,
        )
    )

    s.append(Paragraph("2. Mappers — exact mechanics", styles["h1"]))
    s.extend(
        bullets(
            [
                "One <b>Mapper object</b> is created per <b>input-split</b>.",
                "Therefore: <b># map tasks = # input-splits</b>.",
                "In Hadoop 1.x, a TaskTracker runs the map task for a split; the Mapper is "
                "sent to the DataNode holding (or near) that data.",
                "An input-split contains many <b>records</b>. The framework calls "
                "<b>map()</b> once per record.",
                "<b>Do NOT write a loop over all records of the split</b> — the framework already "
                "does that. Your map() handles <i>one</i> record and emits only essential pairs.",
            ],
            styles,
        )
    )
    s.append(
        callout(
            "Common exam trap: confusing “one Mapper per split” with “map() called once per "
            "split.” map() is per record; Mapper object is per split.",
            styles,
            "exam",
        )
    )

    s.append(Paragraph("3. Shuffle, sort, and partitioners", styles["h1"]))
    s.append(
        Paragraph(
            "After all mappers emit intermediate pairs, the framework:",
            styles["body"],
        )
    )
    s.extend(
        bullets(
            [
                "<b>Partition:</b> getPartition(key, numReducers) assigns each key to a reducer.",
                "<b>Shuffle:</b> ship partitioned pairs across the network to destination reducers.",
                "<b>Group + Sort:</b> at each reducer, group by key and sort by key.",
            ],
            styles,
        )
    )
    s.append(code_block(
        """Default partitioner (hash):
  int getPartition(Key k, int numReducers) {
      return Math.abs(k.hashCode()) % numReducers;
  }
// Partitioner looks at KEY only; ignores value.
// Goal: roughly even key distribution across reducers.""",
        styles,
    ))

    s.append(Paragraph("4. Reducers", styles["h1"]))
    s.extend(
        bullets(
            [
                "<b># reduce tasks</b> is set by the user in job config.",
                "Each Reducer owns one partition of the intermediate key space.",
                "reduce() is invoked for each key (with an iterator over all values for that key).",
                "Within a reducer, keys arrive <b>sorted</b>.",
                "<b>No global key order across different reducers</b> is guaranteed.",
                "Outputs written as <b>r files</b> on DFS (r = number of reducers). Often left "
                "as-is as input to a later job — no need to merge.",
            ],
            styles,
        )
    )

    s.append(Paragraph("5. WordCount — complete algorithm", styles["h1"]))
    s.append(code_block(
        """class Mapper
    method Map(docid a, doc d)
        for all term t in the record r do
            Emit(t, 1)

class Reducer
    method Reduce(term t, integer [c1, c2, …])
        sum = 0
        for all c in [c1, c2, …] do
            sum = sum + c
        Emit(t, sum)

# Example: document "to be or not to be"
# Map emits: (to,1)(be,1)(or,1)(not,1)(to,1)(be,1)
# After shuffle: to→[1,1], be→[1,1], or→[1], not→[1]
# Reduce emits: (to,2)(be,2)(or,1)(not,1)""",
        styles,
    ))

    s.append(Paragraph("6. Hadoop vs Google MapReduce", styles["h1"]))
    s.append(
        simple_table(
            [
                ["Topic", "Hadoop", "Google (classic)"],
                [
                    "Values at reduce",
                    "Iterator; values arbitrarily ordered",
                    "Optional secondary sort on values",
                ],
                [
                    "Reducer output key",
                    "May differ; any # of pairs",
                    "Must equal input key",
                ],
            ],
            col_widths=[1.4 * inch, 2.6 * inch, 2.6 * inch],
        )
    )
    s.append(Spacer(1, 8))
    s.append(Paragraph("General notes", styles["h2"]))
    s.extend(
        bullets(
            [
                "Mappers/reducers may do arbitrary computation on their inputs.",
                "Be careful with external resources (e.g. querying a shared SQL DB from every mapper).",
                "Mappers may emit any number of pairs; types may differ from input.",
                "Reducers may emit any number of final pairs; types may differ from intermediate.",
            ],
            styles,
        )
    )

    s.append(Paragraph("7. Special cases", styles["h1"]))
    s.append(
        simple_table(
            [
                ["Case", "What happens", "Use when"],
                [
                    "No reducers",
                    "Mapper output written directly (1 file per mapper)",
                    "Parse corpus; independently analyze images",
                ],
                [
                    "Identity mapper",
                    "Pass input pairs through",
                    "Want shuffle/group/sort only for reduce-side work",
                ],
                [
                    "Identity reducer",
                    "Just sort & group mapper output",
                    "Need sorted/grouped data, little aggregation",
                ],
                [
                    "Both identity",
                    "Regroup + resort input",
                    "Repartition / resort datasets",
                ],
            ],
            col_widths=[1.3 * inch, 2.5 * inch, 2.8 * inch],
        )
    )
    s.append(Spacer(1, 6))
    s.append(
        callout(
            "You can have Map-only jobs. You cannot have a Reduce-only job with zero mappers — "
            "use identity mappers instead.",
            styles,
            "exam",
        )
    )

    s.append(Paragraph("8. Combiners (preview)", styles["h1"]))
    s.append(
        Paragraph(
            "Combiners are optional local aggregators before shuffle — they reduce network "
            "traffic. Semantics in Hadoop are underspecified (may run 0, 1, or many times). "
            "This course prefers the more reliable <b>in-mapper combining</b> pattern "
            "(Lesson 3) over relying on combiners.",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "A complete job = Mapper + Reducer + optional Combiner + optional Partitioner + "
            "job configuration.",
            styles["body"],
        )
    )

    s.append(Paragraph("9. Appendix — Hadoop 2 & YARN", styles["h1"]))
    s.append(
        Paragraph(
            "<b>YARN</b> (Yet Another Resource Negotiator) decouples resource management from "
            "the MapReduce programming model so Hadoop can run batch MapReduce <i>and</i> "
            "streaming, interactive, and other apps on the same cluster.",
            styles["body"],
        )
    )
    s.append(Paragraph("Core daemons", styles["h2"]))
    s.extend(
        bullets(
            [
                "<b>ResourceManager</b> (one per cluster): global resource arbitration.",
                "<b>NodeManager</b> (per node): launches/monitors <b>containers</b> "
                "(bounded CPU/RAM process slots).",
            ],
            styles,
        )
    )
    s.append(Paragraph("Application run (steps)", styles["h2"]))
    s.extend(
        bullets(
            [
                "Client asks ResourceManager to start an <b>ApplicationMaster</b>.",
                "RM finds a NodeManager to launch AM in a container.",
                "AM may compute alone in that container, or request more containers for "
                "distributed work (MapReduce does the latter).",
            ],
            styles,
        )
    )
    s.append(Paragraph("Schedulers", styles["h2"]))
    s.append(
        simple_table(
            [
                ["Scheduler", "Behavior"],
                ["FIFO", "Queue by submission order; next job waits until previous satisfied"],
                [
                    "Capacity",
                    "Org/queue capacity shares (hierarchical); FIFO inside a queue",
                ],
                [
                    "Fair",
                    "Equalize resources among running apps; new job eventually gets fair share",
                ],
            ],
            col_widths=[1.3 * inch, 5.3 * inch],
        )
    )
    s.append(Spacer(1, 8))
    s.append(Paragraph("Hadoop 2 HDFS improvements", styles["h2"]))
    s.extend(
        bullets(
            [
                "<b>HA NameNode:</b> redundant NameNodes remove 1.x SPoF.",
                "<b>HDFS Federation:</b> multiple independent NameNodes sharing DataNode storage "
                "pool for horizontal metadata scaling.",
            ],
            styles,
        )
    )

    s.append(Paragraph("10. Self-check quiz", styles["h1"]))
    qs = [
        (
            "Q1. What determines the number of map tasks?",
            "The number of input-splits (one Mapper / map task per split).",
        ),
        (
            "Q2. Who calls map() for each record — you or the framework?",
            "The framework. You implement map() for a single record; no outer loop over the split.",
        ),
        (
            "Q3. Are intermediate pairs stored permanently?",
            "No — transient. Only reducer outputs are written persistently to DFS.",
        ),
        (
            "Q4. Are keys globally sorted across all reducers?",
            "No. Sorted within each reducer only.",
        ),
        (
            "Q5. Default partitioner formula?",
            "abs(key.hashCode()) % numReducers — key only.",
        ),
        (
            "Q6. Name three YARN schedulers.",
            "FIFO, Capacity, Fair.",
        ),
        (
            "Q7. What problem does YARN solve vs Hadoop 1?",
            "Separates resource management from MapReduce so diverse apps can share the cluster; "
            "plus HA/federation for NameNode scaling.",
        ),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet — Lesson 2", styles["h1"]))
    s.extend(
        bullets(
            [
                "map:(k1,v1)→[(k2,v2)]; reduce:(k2,[v2])→[(k3,v3)].",
                "Mapper/object & map-task per split; map() per record.",
                "Shuffle = partition + network move + group/sort by key.",
                "#reducers user-set; r output files on DFS.",
                "WordCount: Emit(term,1) then sum.",
                "Map-only OK; reduce-only needs identity mapper.",
                "Combiner optional/unreliable semantics → prefer in-mapper combining later.",
                "YARN: RM + NM + containers; FIFO/Capacity/Fair; HA + Federation in Hadoop 2.",
            ],
            styles,
        )
    )
    return s


# ---------------------------------------------------------------------------
# LESSON 3
# ---------------------------------------------------------------------------
def lesson3(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. Why local aggregation matters",
        "2. In-mapper combining for WordCount",
        "3. Two design principles",
        "4. Advantages & drawbacks (+ memory flush fix)",
        "5. Average problem — naive vs correct",
        "6. Associativity / commutativity rule",
        "7. Full correct algorithms",
        "8. Self-check + cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. Why local aggregation matters", styles["h1"]))
    s.append(
        Paragraph(
            "The <b>communication cost</b> (shuffle across the network) is usually the "
            "dominant cost of a MapReduce job. The winning strategy: organize data so that "
            "you shuffle the <b>least possible</b> intermediate data. Local aggregation = "
            "combine results <i>on the mapper node</i> before shipping.",
            styles["body"],
        )
    )
    s.append(
        callout(
            "“Capture the fort” first — reduce what leaves the mapper before fighting the "
            "network battle.",
            styles,
        )
    )

    s.append(Paragraph("2. In-mapper combining (WordCount)", styles["h1"]))
    s.append(
        Paragraph(
            "Instead of Emit(term, 1) for every occurrence, keep an associative array H inside "
            "the Mapper. Tally counts for the whole input-split, then emit once per unique term "
            "in close().",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Example:</b> “science” appears 10 times in a split → basic WordCount emits "
            "10× (“science”,1); in-mapper version emits 1× (“science”,10).",
            styles["body"],
        )
    )
    s.append(code_block(
        """class Mapper
    method initialize()
        H = new AssociativeArray()          # once per Mapper / input-split

    method map(docid a, doc d)
        for all term t in record r do
            H{t} = H{t} + 1                 # accumulate; do NOT emit yet

    method close()
        for all term t in H do
            Emit(t, H{t})                   # one emit per unique key in this split

# Lifecycle: initialize → map (× each record) → close""",
        styles,
    ))
    s.append(
        Paragraph(
            "This folds combiner logic into the mapper → pattern name: "
            "<b>in-mapper combining</b>. No separate combiner required.",
            styles["body"],
        )
    )

    s.append(Paragraph("3. Two design principles", styles["h1"]))
    s.extend(
        bullets(
            [
                "<b>One key, one emit:</b> a Mapper emits a given key at most once "
                "(per flush, if you flush).",
                "<b>O(1) space for the value:</b> size of each value is independent of how many "
                "records were in the split (e.g. a count or a (sum,count) pair — not a giant list).",
            ],
            styles,
        )
    )

    s.append(Paragraph("4. Advantages vs drawbacks", styles["h1"]))
    s.append(Paragraph("Advantages over Hadoop combiners", styles["h2"]))
    s.extend(
        bullets(
            [
                "<b>Control:</b> you decide exactly when/how aggregation happens. Combiner "
                "semantics are underspecified (may run 0+ times).",
                "<b>Efficiency:</b> you never create the flood of per-token pairs in the first "
                "place. Combiners only shrink what was already emitted.",
            ],
            styles,
        )
    )
    s.append(Paragraph("Drawbacks", styles["h2"]))
    s.extend(
        bullets(
            [
                "<b>Breaks pure functional style:</b> state across records → possible "
                "order-dependent bugs on complex algorithms.",
                "<b>Memory bottleneck:</b> H must fit in RAM for the whole split "
                "(or until flush).",
            ],
            styles,
        )
    )
    s.append(Paragraph("Memory fix — block & flush", styles["h2"]))
    s.append(
        Paragraph(
            "Emit partial results every n records, or when a memory threshold is crossed, then "
            "clear H and continue. Choose n / threshold empirically: too large → OOM; too small → "
            "weaker aggregation.",
            styles["body"],
        )
    )

    s.append(Paragraph("5. Average problem — correctness trap", styles["h1"]))
    s.append(
        Paragraph(
            "Goal: for each user id u, compute mean of session times t. "
            "Naive map emits (u, t); reduce averages the list. That works.",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Wrong in-mapper idea:</b> emit the local average per split. Averages of averages "
            "are wrong when splits have different counts.",
            styles["body"],
        )
    )
    s.append(code_block(
        """Mapper inputs for u1:
  Split A: 1, 2, 3        local avg = 2
  Split B: 4, 5           local avg = 4.5
Wrong reducer: (2+4.5)/2 = 3.25
True mean: (1+2+3+4+5)/5 = 3

Correct partial value = (sum, count):
  Split A emits (u1, (6, 3))
  Split B emits (u1, (9, 2))
  Reducer: sum=15, cnt=5 → avg=3  ✓""",
        styles,
    ))

    s.append(Paragraph("6. Associativity & commutativity rule", styles["h1"]))
    s.append(
        Paragraph(
            "WordCount uses <b>addition</b>, which is associative and commutative — so local "
            "partial sums combine safely. <b>Average is not associative</b>. Rule:",
            styles["body"],
        )
    )
    s.append(
        callout(
            "You may convert to in-mapper combining <i>without changing what the value "
            "represents</i> only if the combine operation is associative and commutative. "
            "Otherwise emit an algebraically sufficient partial (e.g. sum+count for mean).",
            styles,
            "exam",
        )
    )

    s.append(Paragraph("7. Full correct algorithms", styles["h1"]))
    s.append(Paragraph("Average — basic MapReduce", styles["h2"]))
    s.append(code_block(
        """class Mapper
    method map(docid a, doc d)
        u = r.getUserId()
        t = r.getTime()
        Emit(u, t)

class Reducer
    method Reduce(string u, integers [t1, t2, …])
        sum = 0; cnt = 0
        for all t in [t1, t2, …] do
            sum = sum + t; cnt = cnt + 1
        Emit(u, sum / cnt)""",
        styles,
    ))
    s.append(Paragraph("Average — in-mapper combining (correct)", styles["h2"]))
    s.append(code_block(
        """class Mapper
    method initialize()
        H = new AssociativeArray()   # u → Pair(sum, count)

    method map(docid a, doc d)
        u = r.getUserId(); t = r.getTime()
        p = new Pair(t, 1)
        if H{u} is null: H{u} = p
        else:            H{u} = H{u} + p   # element-wise: (s1+s2, c1+c2)

    method close()
        for all u in H do
            Emit(u, H{u})              # value type changed → update Reducer!

class Reducer
    method Reduce(string u, pairs [(t1,c1), (t2,c2), …])
        sum = 0; cnt = 0
        for all (t, c) in pairs do
            sum += t; cnt += c
        Emit(u, sum / cnt)""",
        styles,
    ))

    s.append(Paragraph("8. Self-check quiz", styles["h1"]))
    qs = [
        (
            "Q1. What is usually the #1 cost of MapReduce?",
            "Network communication / shuffle of intermediate data.",
        ),
        (
            "Q2. Lifecycle methods for in-mapper combining?",
            "initialize() → map() per record → close() emit aggregated pairs.",
        ),
        (
            "Q3. Two advantages vs combiners?",
            "Deterministic control of aggregation; fewer pairs created (not just fewer shuffled).",
        ),
        (
            "Q4. Two drawbacks?",
            "Stateful/non-functional; memory pressure — mitigate with block/flush.",
        ),
        (
            "Q5. Why can’t you Emit(local_avg) for the mean?",
            "Mean is not associative; need (sum, count) partials.",
        ),
        (
            "Q6. State the two design principles.",
            "One key one emit; O(1) value size w.r.t. #records in split.",
        ),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet — Lesson 3", styles["h1"]))
    s.extend(
        bullets(
            [
                "Minimize shuffle = maximize local aggregation.",
                "In-mapper combining: hash tally in Mapper; emit in close().",
                "Better than combiner: controlled + fewer objects created.",
                "Watch RAM; flush every n records / memory threshold.",
                "Associative+commutative ops → safe local combine of same value type.",
                "Mean needs (sum, count); never average of averages.",
                "Changing Emit value type forces Reducer signature change.",
            ],
            styles,
        )
    )
    return s


# ---------------------------------------------------------------------------
# LESSON 4
# ---------------------------------------------------------------------------
def lesson4(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. Events, windows, co-occurrence matrix",
        "2. Worked window examples",
        "3. Pairs pattern (algorithm + partition/sort)",
        "4. Stripes pattern (algorithm)",
        "5. Pairs vs Stripes comparison",
        "6. Relative frequencies note (partition rule)",
        "7. Self-check + cram sheet",
        "8. Course quiz bank (MCQ + T/F with answers)",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. Finding hidden patterns with co-occurrence", styles["h1"]))
    s.append(
        Paragraph(
            "Many analytics problems reduce to counting how often things appear "
            "<b>together</b> in a meaningful neighborhood. The course abstracts this with "
            "two ideas: <b>Event</b> and <b>Window</b>. Together they let one algorithm "
            "family serve shopping baskets, text, logs, time series, etc.",
            styles["body"],
        )
    )
    s.append(Paragraph("Events", styles["h2"]))
    s.extend(
        bullets(
            [
                "Anything of interest can be an event, represented by an ID (often an integer).",
                "Example purchase: Gone With the Wind→145, Titanic→329, Life of Pi→278 → "
                "record <font face='Courier'>145 329 278 …</font>",
                "One record = sequence of events for one entity (e.g. one customer).",
                "Different records = different entities.",
            ],
            styles,
        )
    )
    s.append(Paragraph("Window", styles["h2"]))
    s.append(
        Paragraph(
            "Given event x, Window(x) is the set/multiset of related events defined by the "
            "problem. The definition is chosen by you:",
            styles["body"],
        )
    )
    s.extend(
        bullets(
            [
                "Next two items after x",
                "All items after x until x repeats (or end of list)",
                "Words after x in the same sentence / chapter",
                "Events within two weeks after x",
            ],
            styles,
        )
    )
    s.append(Paragraph("Co-occurrence matrix", styles["h2"]))
    s.append(
        Paragraph(
            "Square <b>n × n</b> matrix for n distinct events. Cell <b>m<sub>ij</sub></b> = "
            "number of times j appears in all windows of i (across the whole dataset).",
            styles["body"],
        )
    )

    s.append(Paragraph("2. Worked window examples", styles["h1"]))
    s.append(
        Paragraph(
            "Sequence: <font face='Courier'>8 9 7 8 7 2</font>",
            styles["body"],
        )
    )
    s.append(Paragraph("Definition A — next two distinct following events", styles["h2"]))
    s.append(code_block(
        """Definition A (next two following events), from each occurrence:
  W(8)={9,7}, W(9)={7,8}, W(7)={8,2}, W(8)={7,2}, W(7)={2}, W(2)={}""",
        styles,
    ))
    s.append(Paragraph("Definition B — after x until next x (or end)", styles["h2"]))
    s.append(code_block(
        """W(x) = { y | y appears after this x and before the next x (or EOF) }

For 8 9 7 8 7 2:
  W(8)={9,7}
  W(9)={7,8,7,2}
  W(7)={8}
  W(8)={7,2}
  W(7)={2}
  W(2)={}""",
        styles,
    ))
    s.append(
        Paragraph(
            "Second sequence in slides: <font face='Courier'>7 2 8 4 2 1</font> with "
            "definition B. Count how often 2 appears in all windows of 7 → "
            "<b>m<sub>72</sub> = 3</b> (course result when both sequences are considered "
            "together as in the lecture example).",
            styles["body"],
        )
    )
    s.append(
        callout(
            "On exams, they may change the window definition. Always restate Window(x) "
            "before counting. Matrix cell m_ij counts j inside windows of i — order of "
            "subscript matters.",
            styles,
            "exam",
        )
    )

    s.append(Paragraph("3. Pairs approach", styles["h1"]))
    s.append(
        Paragraph(
            "Emit a key for every ordered co-occurring pair (u, v) with value 1 (or a count), "
            "then sum at the reducer. Absolute frequency of pair (u,v) = m<sub>uv</sub>.",
            styles["body"],
        )
    )
    s.append(code_block(
        """class Mapper
    method Map(docid a, doc d)
        for all term u in record r do
            for all term v in Window(u) do
                Emit( (u, v), 1 )

class Reducer
    method Reduce(Pair(u, v), Integer [c1, c2, …])
        s = 0
        for all c in [c1, c2, …] do
            s = s + c
        Emit( (u, v), s )""",
        styles,
    ))
    s.append(Paragraph("Sorting & partitioning for pairs", styles["h2"]))
    s.append(
        Paragraph(
            "Composite key (u, v) needs a consistent sort and a partitioner that keeps all "
            "pairs sharing the same u on the same reducer (critical for relative frequencies "
            "later):",
            styles["body"],
        )
    )
    s.append(code_block(
        """// Partition on LEFT element only (u)
int getPartition(key k, int numReducers)
    return Math.abs(k.left.hashCode()) % numReducers

// Sort by u first, then v
int compareTo(O1, O2)
    k = compareTo(O1.left, O2.left)
    if (k != 0) return k
    return compareTo(O1.right, O2.right)""",
        styles,
    ))
    s.append(
        callout(
            "Partition Rule: partition must depend only on u of key (u,v) — never on v alone — "
            "so all stripes/pairs for one left event land at one reducer.",
            styles,
            "exam",
        )
    )

    s.append(Paragraph("4. Stripes approach", styles["h1"]))
    s.append(
        Paragraph(
            "Instead of one emit per (u,v), build a small associative array (stripe) of all "
            "co-occurring v’s for a fixed u inside the record, emit (u, stripe), and "
            "element-wise-add stripes in the reducer.",
            styles["body"],
        )
    )
    s.append(code_block(
        """class Mapper
    method Map(docid a, doc d)
        for all term u in record r do
            H = new AssociativeArray
            for all term v in Window(u) do
                H{v} = H{v} + 1
            Emit(u, H)                    # one stripe per u occurrence (or per u in record)

class Reducer
    method Reduce(term u, AssociativeArray [H1, H2, …])
        HFINAL = new AssociativeArray
        for all stripe H in [H1, H2, …] do
            HFINAL = HFINAL + H           # element-wise addition
        Emit(u, HFINAL)                   # entire row of co-occurrence matrix""",
        styles,
    ))

    s.append(Paragraph("5. Pairs vs Stripes", styles["h1"]))
    s.append(
        simple_table(
            [
                ["Aspect", "Pairs", "Stripes"],
                [
                    "Key",
                    "Pair (u,v)",
                    "Single u",
                ],
                [
                    "Value",
                    "Count (integer)",
                    "Associative array / map v→count",
                ],
                [
                    "Shuffle traffic",
                    "Many small pairs; less compact",
                    "Fewer, fatter values; more compact",
                ],
                [
                    "Sorting benefit",
                    "Framework sorts pairs; easy per-cell counts",
                    "Must merge maps; more CPU at reduce",
                ],
                [
                    "Memory at reduce",
                    "Light (one cell)",
                    "Must hold whole stripe/row",
                ],
                [
                    "Matrix row",
                    "Assembled from many keys with same u",
                    "Emitted as one object HFINAL",
                ],
            ],
            col_widths=[1.4 * inch, 2.5 * inch, 2.7 * inch],
        )
    )
    s.append(Spacer(1, 8))
    s.append(
        Paragraph(
            "Both compute the same co-occurrence information. Stripes usually shuffle less; "
            "pairs are simpler and more scalable when stripes would be huge/sparse in awkward ways. "
            "You can also apply in-mapper combining on top of either pattern.",
            styles["body"],
        )
    )

    s.append(Paragraph("6. Absolute frequencies & relative frequencies", styles["h1"]))
    s.append(
        Paragraph(
            "<b>Absolute frequency</b> of (u,v) is the raw count m<sub>uv</sub> — what both "
            "algorithms above compute. <b>Relative frequency</b> is m<sub>uv</sub> / Σ<sub>v</sub> "
            "m<sub>uv</sub> (fraction of u’s neighborhood that is v). Relative frequencies require "
            "that all pairs/stripes for a given u reach the <b>same reducer</b> so the marginal "
            "total can be computed — hence the partition-on-u rule and left-then-right sort for pairs.",
            styles["body"],
        )
    )

    s.append(Paragraph("7. Self-check quiz", styles["h1"]))
    qs = [
        (
            "Q1. What does cell m_ij store?",
            "How many times event j appears in all windows of event i.",
        ),
        (
            "Q2. What do Event + Window buy you?",
            "A reusable abstraction so the same co-occurrence algorithms apply across domains.",
        ),
        (
            "Q3. Pairs emit what?",
            "((u,v), 1) then sum → ((u,v), count).",
        ),
        (
            "Q4. Stripes emit what?",
            "(u, associative array of v→counts), merged by element-wise add at reduce.",
        ),
        (
            "Q5. Why partition on u only for pair keys?",
            "So all pairs for the same left event go to one reducer (needed for relative freq / row ops).",
        ),
        (
            "Q6. One advantage of stripes over pairs?",
            "More compact intermediate data / less network traffic typically.",
        ),
        (
            "Q7. One advantage of pairs over stripes?",
            "Simpler values; less memory pressure from large maps; natural fine-grained aggregation.",
        ),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet — Lesson 4", styles["h1"]))
    s.extend(
        bullets(
            [
                "Event IDs in records; Window(x) defined by the problem.",
                "Co-occurrence matrix m_ij = counts of j in windows of i.",
                "Pairs: Emit((u,v),1) → sum. Partition/sort by u then v; partition on u.",
                "Stripes: Emit(u, map) → element-wise merge maps.",
                "Stripes = less shuffle, fatter values; Pairs = simpler, finer-grained.",
                "Relative frequency needs all data for u at one reducer.",
                "Matrix is square (n×n). High m_ij ⇒ after i, j may happen with higher chance "
                "(quiz True). Absolute count still; relative frequency is Lesson 5.",
            ],
            styles,
        )
    )

    s.append(PageBreak())
    s.extend(lesson4_quiz_content(styles))
    return s


def lesson4_quiz_content(styles):
    """Course-style quiz bank for Lesson 4 (Pairs / Stripes / co-occurrence)."""
    s = []
    s.append(Paragraph("8. Course quiz bank — Lesson 4", styles["h1"]))
    s.append(
        Paragraph(
            "Practice with real quiz-style items. Try to answer before reading the explanation.",
            styles["body"],
        )
    )

    s.append(Paragraph("Multiple choice", styles["h2"]))
    mcqs = [
        (
            "Q1. What is the purpose of the co-occurrence matrix?",
            [
                "A. To store user preferences",
                "B. To visualize data trends",
                "C. To find hidden patterns in data",
                "D. To calculate probabilities",
            ],
            "C",
            "The course uses the co-occurrence matrix to unearth hidden patterns in historical "
            "data. High cell values are used as a signal that the column event may follow "
            "the row event with higher possibility / chance (BD Quiz 4 grades those True).",
        ),
        (
            "Q2. In the context of co-occurrence matrices, what does a ‘window’ represent?",
            [
                "A. A graphical user interface",
                "B. A set of events following a given event",
                "C. A time interval between events",
                "D. A method to sort data",
            ],
            "B",
            "Window(x) is the set of related events defined for event x (e.g. the next two "
            "items after x, or events after x until x repeats / end of list). A time span may "
            "define the window, but the window itself is the set of events.",
        ),
    ]
    for q, choices, ans, why in mcqs:
        s.append(Paragraph(q, styles["h3"]))
        for c in choices:
            s.append(Paragraph(c, styles["bullet"]))
        s.append(Paragraph(f"<b>Answer: {ans}</b> — {why}", styles["body"]))

    s.append(Paragraph("True / False", styles["h2"]))
    tfs = [
        (
            "Q3. The co-occurrence matrix is always a rectangular matrix.",
            "False",
            "It is a square n × n matrix, where n is the number of events.",
        ),
        (
            "Q4. The ‘pairs’ approach emits a pair of terms and a count of 1 for each co-occurrence.",
            "True",
            "Mapper does Emit((u, v), 1) for each v in Window(u).",
        ),
        (
            "Q5. A cell with a high value in a co-occurrence matrix means that after the row "
            "happens the column may happen with a higher possibility.",
            "True",
            "m_ij counts how often column event j appears in windows of row event i. A high "
            "value means j followed i often in the data, so after i, j may happen with higher "
            "possibility. (Course quiz interpretation — this is the point of the matrix for "
            "pattern finding / suggestions.)",
        ),
        (
            "Q6. Typically, in the Stripes approach the mapper emits a Key that is composed "
            "of a single Value.",
            "True",
            "Stripes key is a single term u (value is the associative array / stripe).",
        ),
        (
            "Q7. The mapper emits an associative array as Value while using Pairs approach.",
            "False",
            "Pairs value is an integer (usually 1). The associative array is used in Stripes.",
        ),
        (
            "Q8. From the co-occurrence matrix for buying things, we can find out if there is "
            "a high chance that an item is purchased after another item.",
            "True",
            "For purchase sequences, a high m_ij means item j often appears in the window "
            "after item i, so the matrix tells you if there is a high chance j is bought after "
            "i. That is a main use case of co-occurrence (recommendations / next-item patterns).",
        ),
        (
            "Q9. A valid Window definition is: event “b” appears after event “a” and before "
            "the end of the list.",
            "True",
            "That is a valid style of Window(a): related events after a (e.g. until EOF, or "
            "until another a).",
        ),
        (
            "Q10. Transcendental consciousness is described as the source of all patterns in life.",
            "True",
            "From Lesson 4 Connecting the Parts of Knowledge.",
        ),
    ]
    for q, ans, why in tfs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer: {ans}</b> — {why}", styles["body"]))

    s.append(Paragraph("Short answer (assignment style)", styles["h2"]))
    s.append(
        Paragraph(
            "Q11. What is the difference between the Pairs and Stripes approaches for "
            "calculating absolute frequency in MapReduce?",
            styles["h3"],
        )
    )
    s.append(
        Paragraph(
            "<b>Answer:</b> Both compute the same absolute co-occurrence counts. Pairs emits "
            "((u,v), 1) and the reducer sums each pair (one matrix cell at a time). Stripes "
            "emits (u, H) where H is an associative array of co-occurring v counts, and the "
            "reducer merges arrays element-wise (one row at a time). Stripes usually shuffles "
            "less but uses fatter values; Pairs is simpler with more intermediate pairs.",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "Q12. If you want your MapReduce job to use two Reducers, do you need to write a "
            "custom Partitioner when using the Pairs or Stripes approach for absolute "
            "frequency computation? Explain.",
            styles["h3"],
        )
    )
    s.append(
        Paragraph(
            "<b>Answer:</b> No. Set numReduceTasks = 2. Absolute frequency only needs identical "
            "keys on the same reducer; the default hash partitioner already does that for pair "
            "keys (u,v) and for stripe keys u. A custom partitioner on u only is for relative "
            "frequency, not absolute frequency.",
            styles["body"],
        )
    )

    s.append(Paragraph("Quick answer key", styles["h2"]))
    s.append(
        Paragraph(
            "1C · 2B · 3F · 4T · 5T · 6T · 7F · 8T · 9T · 10T · "
            "11 Pairs=cell / Stripes=row · 12 No custom partitioner for absolute freq",
            styles["callout"],
        )
    )
    return s


def lesson4_quiz_only(styles):
    s = []
    s.append(
        Paragraph(
            "Use this as a timed practice sheet. Cover the answers, then check.",
            styles["body"],
        )
    )
    s.extend(lesson4_quiz_content(styles))
    return s



# ---------------------------------------------------------------------------
# LESSON 5 -- Order Inversion & Secondary Sorting
# ---------------------------------------------------------------------------
def lesson5(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. Absolute vs relative frequencies",
        "2. Relative frequencies -- Stripes (easy)",
        "3. Relative frequencies -- Pairs + order inversion",
        "4. Partition, sort, and the special token *",
        "5. Worked relative-frequency example",
        "6. Secondary sorting (value to key conversion)",
        "7. Weather sensor example + 3-field comparator",
        "8. Sync techniques summary",
        "9. Self-check + cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. Absolute vs relative frequencies", styles["h1"]))
    s.append(Paragraph(
        "Lesson 4 Pairs/Stripes compute <b>absolute</b> co-occurrence counts m_uv. "
        "<b>Relative frequency</b> of v given u is f(u,v) = m_uv / sum over v' of m_u,v'. "
        "Relative frequencies often give deeper insight than raw counts.",
        styles["body"]))

    s.append(Paragraph("2. Relative frequencies -- Stripes (easy)", styles["h1"]))
    s.append(Paragraph(
        "With stripes you already have the whole row at the reducer. Sum the stripe, "
        "then divide each cell by that total.",
        styles["body"]))
    s.append(code_block(
        """class Mapper
    method Map(docid a, doc d)
        for all term u in record r do
            H = new AssociativeArray
            for all term v in Window(u) do
                H{v} = H{v} + 1
            Emit(u, H)

class Reducer
    method Reduce(u, [H1, H2, H3, ...])
        Hf = new AssociativeArray
        for all stripe H in [H1, H2, ...] do
            Hf = Hf + H              // element-wise add
        s = Sum(Hf)                  // row total
        Emit(u, Hf / s)              // each cell / s  -> relative freqs""",
        styles))

    s.append(Paragraph("3. Relative frequencies -- Pairs + order inversion", styles["h1"]))
    s.append(Paragraph(
        "Problem: with pairs you see one cell (u,v) at a time -- you do <b>not</b> yet have "
        "the row sum when you process that cell. Solution: compute the row aggregate "
        "<b>before</b> any individual cells for that u. Pattern name: <b>order inversion</b>.",
        styles["body"]))
    s.append(Paragraph(
        "Mapper trick: every time you Emit((u,v), 1), also Emit((u, *), 1) where * is a "
        "special token that is not real data and sorts <b>before</b> every real v.",
        styles["body"]))
    s.append(code_block(
        """class Mapper
    method Map(docid a, doc d)
        for all term u in record r do
            for all term v in Window(u) do
                Emit((u, v), 1)
                Emit((u, *), 1)     // contributes to row total for u

class Reducer
    method initialize()
        sum = 0
    method Reduce(Pair(u, v), Integer [c1, c2, ...])
        s = 0
        for all c in [c1, c2, ...] do
            s = s + c
        if (v == "*")
            sum = s                 // row total arrives FIRST
        else
            Emit((u, v), s / sum)   // relative frequency""",
        styles))
    s.append(callout(
        "Order inversion = arrange keys so the aggregate (* key) is processed before the "
        "parts. Avoids a second MapReduce job just to get the totals.",
        styles, "exam"))

    s.append(Paragraph("4. Partition, sort, and the special token *", styles["h1"]))
    s.extend(bullets([
        "<b>Ordering:</b> primary sort by u; secondary by v. Require (u,*) &lt; (u,v) for all v "
        "(i.e. * &lt; every real event).",
        "<b>* token examples:</b> if events are positive ints use 0; if strings use \"*\".",
        "<b>Partition rule:</b> partition on u only so all (u,*) and (u,v) for the same u "
        "land on the same reducer.",
    ], styles))
    s.append(code_block(
        """int getPartition(key k, int numReducers)
    return Math.abs(k.left.hashCode()) % numReducers

int compareTo(O1, O2)
    k = compareTo(O1.left, O2.left)
    if (k != 0) return k
    return compareTo(O1.right, O2.right)   // with * defined to sort first""",
        styles))

    s.append(Paragraph("5. Worked example", styles["h1"]))
    s.append(code_block(
        """At reducer for u=apple (after shuffle/sort):
  (apple, *)       [10,15,5,10]   -> sum = 40
  (apple, grape)   [2,6,2]        -> f = 10/40
  (apple, peach)   [3,1]          -> f = 4/40
  (apple, sberry)  [1,2,2,1]      -> f = 6/40
  (beets, *)       [30,10,60]     -> sum = 100

Quiz trap: if (apple,*) does not arrive first (bad sort) or is split across
reducers (bad partition), relative frequencies are wrong.""",
        styles))

    s.append(Paragraph("6. Secondary sorting (value to key conversion)", styles["h1"]))
    s.append(Paragraph(
        "Hadoop sorts intermediate pairs by <b>key</b> only -- values are not sorted. "
        "In Hadoop you fake value-sorting: <b>put anything you want sorted into the key</b>, "
        "then regroup after shuffle.",
        styles["body"]))
    s.append(callout(
        "Rule: anything that must be sorted or grouped must be part of the key. "
        "Sort via comparator; group via getPartition.",
        styles))

    s.append(Paragraph("7. Weather sensor example", styles["h1"]))
    s.append(Paragraph(
        "Want data grouped by sensor s, sorted by time t within each sensor. "
        "Emit key (s, t) and partition on s only; sort by s then t.",
        styles["body"]))
    s.append(code_block(
        """class Mapper
    method map(docid a, doc d)
        t = getTime(); s = getSensorID(); d = getData()
        Emit((s, t), d)

class Reducer
    method reduce((s, t), [d])
        Emit((s, t), d)

// partition on sensor only; compareTo: s first, then t""",
        styles))
    s.append(Paragraph("3-field comparator quiz (answer)", styles["h2"]))
    s.append(Paragraph(
        "Sort by x descending, then y ascending, then z descending:",
        styles["body"]))
    s.append(code_block(
        """int compareTo(o1, o2)
    k = compareTo(o1.x, o2.x)
    if (k != 0) return -k          // descending x
    k = compareTo(o1.y, o2.y)
    if (k != 0) return k           // ascending y
    return -compareTo(o1.z, o2.z)  // descending z""",
        styles))

    s.append(Paragraph("8. Synchronization techniques (summary)", styles["h1"]))
    s.extend(bullets([
        "Construct complex keys/values that bring needed data together (pairs, stripes, "
        "order inversion, secondary sort).",
        "Use mapper/reducer initialize() and close() for stateful patterns "
        "(in-mapper combining, streaming postings assembly).",
    ], styles))

    s.append(Paragraph("9. Self-check quiz", styles["h1"]))
    qs = [
        ("Q1. Why is relative frequency hard with plain pairs?",
         "You see one cell at a time and lack the row total until all cells are seen."),
        ("Q2. What does order inversion achieve?",
         "Processes an aggregate (* key) before the individual parts in one job."),
        ("Q3. Why partition on u only?",
         "So (u,*) and all (u,v) share one reducer."),
        ("Q4. How do you sort values in Hadoop?",
         "Value-to-key conversion: move the sort field into the composite key."),
        ("Q5. Stripe relative frequency formula?",
         "Merge stripes, sum all entries, divide each entry by that sum."),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet -- Lesson 5", styles["h1"]))
    s.extend(bullets([
        "Relative f(u,v) = count(u,v) / row_total(u).",
        "Stripes: sum stripe then divide -- easy.",
        "Pairs: Emit((u,v),1) and ((u,*),1); * sorts first; partition on u; "
        "reducer stores sum then emits s/sum.",
        "Order inversion = aggregate before parts in one MR job.",
        "Hadoop: no value sort -- put sort fields in the key (secondary sort).",
        "Comparator: negate for descending; partition groups, comparator orders.",
    ], styles))
    return s


# ---------------------------------------------------------------------------
# LESSON 6 -- Inverted Indexing, Compression, PageRank
# ---------------------------------------------------------------------------
def lesson6(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. What is an inverted index?",
        "2. MapReduce algorithm (with in-mapper TF)",
        "3. Index compression and d-gaps",
        "4. Byte-aligned (varInt), Simple-9, Elias-gamma",
        "5. PageRank (intuition + iteration)",
        "6. Self-check + cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. What is an inverted index?", styles["h1"]))
    s.append(Paragraph(
        "Nearly all full-text search engines use an <b>inverted index</b>: given a term, "
        "return the list of documents that contain it.",
        styles["body"]))
    s.extend(bullets([
        "Collection of <b>postings lists</b> -- one list per term.",
        "A <b>posting</b> = (docId, payload). Course uses <b>term frequency</b>.",
        "Postings kept sorted (e.g. by docId).",
        "DocIds may encode domain locality or quality (better PageRank -> smaller id).",
        "Auxiliary map: integer docId to URL.",
        "Query: fetch postings; boolean OR = union, AND = intersection.",
    ], styles))

    s.append(Paragraph("2. MapReduce inverted indexing", styles["h1"]))
    s.append(Paragraph(
        "Mapper tallies term frequencies inside one document (in-mapper style), then emits "
        "composite key (term, docId) with frequency. Reducer streams postings in term order "
        "and emits one postings list per term.",
        styles["body"]))
    s.append(code_block(
        """class Mapper
    method Initialize
        H <- new AssociativeArray
    method Map(docid n, doc d)
        for all term t in doc d do
            H{t} <- H{t} + 1
    method close
        for all term t in H do
            Emit((t, n), H{t})      // key sorts by term then docId

class Reducer
    method Initialize
        tprev <- empty; P <- new PostingsList
    method Reduce((t, n), [f])
        if (t != tprev && tprev != empty) then
            Emit(term tprev, postings P); P.Reset()
        P.Add(new Pair(n, f)); tprev <- t
    method Close
        Emit(term tprev, postings P)""",
        styles))
    s.append(callout(
        "Need keys sorted by term then docId, and all postings for one term on the same "
        "reducer -- partition on term (left of key).",
        styles, "exam"))

    s.append(Paragraph("3. Index compression and d-gaps", styles["h1"]))
    s.append(Paragraph(
        "Postings are long streams of integers. Sorted docIds compress well via <b>d-gaps</b> "
        "(store differences instead of absolute ids):",
        styles["body"]))
    s.append(code_block(
        """[(3,2), (7,3), (12,1), (49,1), (55,2), ...]
-> gaps: [(3,2), (4,3), (5,1), (37,1), (6,2), ...]
  because 7-3=4, 12-7=5, 49-12=37, 55-49=6
Stream of ints: 3 2 4 3 5 1 37 1 6 2""",
        styles))

    s.append(Paragraph("4. Three compression families", styles["h1"]))
    s.append(Paragraph("Byte-aligned -- varInt", styles["h2"]))
    s.append(Paragraph(
        "Use as many bytes as needed. High-order bit of each byte = continuation bit: "
        "set to 1 on the <b>last</b> (lowest) byte, 0 elsewhere.",
        styles["body"]))
    s.append(code_block(
        """127 -> 11111111          (one byte; continuation=1)
128 -> 00000001 10000000  (two bytes)""",
        styles))
    s.append(Paragraph("Word-aligned -- Simple-9", styles["h2"]))
    s.append(Paragraph(
        "Pack into 32-bit words: 4-bit selector + 28 data bits. Nine ways to split the 28 "
        "bits among 1..28 integers -> name Simple-9.",
        styles["body"]))
    s.append(Paragraph("Bit-aligned -- Elias-gamma", styles["h2"]))
    s.append(Paragraph(
        "For integer x &gt; 0: length n = 1 + floor(log2 x) in unary, remainder "
        "r = x - 2^floor(log2 x) in binary using n-1 bits.",
        styles["body"]))
    s.append(code_block(
        """x = 10. Binary of 10 is 1010 (4 bits).
Dr. Nair trick: write (4-1)=3 ones, then 0, then last (4-1) bits of binary:
  111 0 010  ->  1110010""",
        styles))

    s.append(Paragraph("5. PageRank (course-level)", styles["h1"]))
    s.extend(bullets([
        "n pages -> initialize each PageRank = 1/n.",
        "Iterate: new PR(page) = sum over incoming links of (PR(source) / outdegree(source)) "
        "using <b>previous</b> iteration values.",
        "Do not mix newly computed ranks into the same iteration.",
        "Repeat until stable; then sort for search ranking.",
    ], styles))
    s.append(code_block(
        """Example 5 pages A-E, init all 0.2
Step1 A: from D (1/2 of 0.2) + E (all of 0.2) = 0.1+0.2 = 0.3
Step1 B: from A (1/2 of 0.2) = 0.1
... (use step-0 values for all of step 1)
Step2 uses only step-1 values, etc.""",
        styles))

    s.append(Paragraph("6. Self-check quiz", styles["h1"]))
    qs = [
        ("Q1. What is a posting?", "docId + payload (e.g. term frequency)."),
        ("Q2. Boolean AND/OR on postings?", "Intersection / union of postings lists."),
        ("Q3. Why d-gaps?", "Sorted docIds -> small differences -> better compression."),
        ("Q4. Encode 10 with Elias-gamma?", "1110010."),
        ("Q5. PageRank update uses which step values?", "Always the previous iteration ranks."),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet -- Lesson 6", styles["h1"]))
    s.extend(bullets([
        "Inverted index = postings lists per term; posting=(docId,tf); sorted by docId.",
        "MR: Emit((t,docId),tf) after local TF; reducer builds list per term.",
        "d-gaps -> varInt / Simple-9 / Elias-gamma.",
        "varInt: continuation bit 1 on last byte.",
        "Simple-9: 4-bit selector + 28 data bits, 9 packings.",
        "Elias-gamma: unary length + binary remainder; 10 -> 1110010.",
        "PageRank: init 1/n; iterate with prior-step ranks; sort when stable.",
    ], styles))
    return s


# ---------------------------------------------------------------------------
# LESSON 7 -- Bayes Classifier
# ---------------------------------------------------------------------------
def lesson7(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. Generative approach overview",
        "2. Probability, conditional probability, Bayes rule",
        "3. Expected value and variance",
        "4. Independence, covariance, correlation",
        "5. Multi-feature / bivariate Gaussian (idea)",
        "6. Self-check + cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. Generative approach", styles["h1"]))
    s.append(Paragraph(
        "A Bayes classifier is grounded in probability. The <b>generative</b> idea: fit a "
        "probability distribution <b>separately for each class</b>, then classify a new point "
        "by picking the class with highest score.",
        styles["body"]))
    s.append(code_block(
        """Training:
  For each class c: fit Pc(x) from points labeled c
  Prior pc = fraction of training labeled c

Classify new x:
  Compute score_c = pc * Pc(x) for each class
  Predict argmax_c score_c

Example: p1=0.1, p2=0.5, p3=0.4 -> compare p1 P1(x), p2 P2(x), p3 P3(x).""",
        styles))

    s.append(Paragraph("2. Probability toolkit (must-know formulas)", styles["h1"]))
    s.append(Paragraph("Sample space and events", styles["h2"]))
    s.append(Paragraph(
        "Roll two dice: 36 equally likely outcomes, each 1/36. Event A = sum to 10 -> "
        "{(4,6),(5,5),(6,4)} -> P(A)=3/36=1/12.",
        styles["body"]))
    s.append(Paragraph("Conditional probability and Bayes", styles["h2"]))
    s.append(code_block(
        """P(A|B) = P(A and B) / P(B)
P(A and B) = P(A) P(B|A) = P(B) P(A|B)

Bayes rule:
  P(A|B) = P(A) P(B|A) / P(B)

Law of total probability (A and A'):
  P(B) = P(A)P(B|A) + P(A')P(B|A')
  NOTE: P(B) != P(B|A) + P(B|A')   // common trap!

Partition A1..An of S:
  P(B) = sum P(Ai) P(B|Ai)""",
        styles))
    s.append(Paragraph(
        "<b>Coin example:</b> 9 fair coins + 1 always-tails. Pick coin at random, flip 4 times. "
        "A = unfair coin, B = all tails. P(B|A)=1, P(B|A')=1/16, P(A)=0.1 -> "
        "P(B)=0.1*1 + 0.9*0.0625 = 0.15625. Then P(A|B)=0.1/0.15625 ~ 0.64.",
        styles["body"]))
    s.append(callout(
        "Memorize Bayes rule and total-probability. Exams love the trap "
        "P(B) != P(B|A)+P(B|A').",
        styles, "exam"))

    s.append(Paragraph("3. Expected value and variance", styles["h1"]))
    s.append(code_block(
        """E(X) = sum x P(x)
Fair die: E(X) = 3.5
Biased coin X in {0,1}, P(X=1)=p -> E(X)=p

If Y = aX + b:  E(Y) = a E(X) + b
Var(X) = E((X-mu)^2) = E(X^2) - [E(X)]^2
If Y = aX + b:  Var(Y) = a^2 Var(X)
std(X) = sqrt(Var(X))

Example {1..5} uniform: E=3, E(X^2)=11, Var=11-9=2, std=sqrt(2)
Is E(X^2)=E(X)^2? Generally NO.""",
        styles))

    s.append(Paragraph("4. Independence, covariance, correlation", styles["h1"]))
    s.extend(bullets([
        "X,Y independent iff P(x,y)=P(x)P(y) for all x,y.",
        "Card suit and rank: independent. Heads-count and last-flip-heads over 3 flips: "
        "NOT independent.",
        "cov(X,Y)=E(XY)-E(X)E(Y).",
        "corr(X,Y)=cov(X,Y)/(std(X) std(Y)) -- dimensionless, in [-1,1].",
        "Covariance direction + scale-dependent size; correlation comparable strength.",
    ], styles))
    s.append(code_block(
        """Worked joint table (course):
E(X)=0.55, E(Y)=15.5, E(XY)=8
cov = 8 - 0.55*15.5 = -0.525
corr ~ -0.2121   (negative association)""",
        styles))

    s.append(Paragraph("5. Why multiple features / bivariate Gaussian", styles["h1"]))
    s.append(Paragraph(
        "One feature is often not enough to separate classes. Generative models can use "
        "joint distributions over feature vectors -- e.g. <b>bivariate (2-D) normal / Gaussian</b>. "
        "Decision boundaries come from comparing class scores pc*Pc(x).",
        styles["body"]))
    s.append(Paragraph(
        "Course flow: (1) estimate per-class parameters from data; "
        "(2) form joint / posterior scores and classify.",
        styles["body"]))

    s.append(Paragraph("6. Self-check quiz", styles["h1"]))
    qs = [
        ("Q1. Generative classifier picks which class?",
         "The class maximizing prior * class-conditional density: pc Pc(x)."),
        ("Q2. State Bayes rule.",
         "P(A|B)=P(A)P(B|A)/P(B)."),
        ("Q3. Why is P(B)!=P(B|A)+P(B|A')?",
         "Must weight by P(A) and P(A'); conditional probs alone need not average to P(B)."),
        ("Q4. Var formula shortcut?",
         "E(X^2)-[E(X)]^2."),
        ("Q5. Independence test?",
         "Check P(x,y)=P(x)P(y) for all pairs; one counterexample kills independence."),
        ("Q6. Why correlation if we have covariance?",
         "Correlation is scale-free in [-1,1], so strength is comparable across units."),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet -- Lesson 7", styles["h1"]))
    s.extend(bullets([
        "Generative: fit Pc(x) per class; predict argmax pc Pc(x).",
        "P(A|B)=P(A and B)/P(B); Bayes; total prob with priors.",
        "E(aX+b)=aE(X)+b; Var=E(X^2)-mu^2; Var(aX+b)=a^2 Var(X).",
        "Indep: P(x,y)=P(x)P(y); cov=E(XY)-mux muy; corr=cov/(sx sy).",
        "Multi-feature -> joint models (e.g. bivariate Gaussian) + decision boundaries.",
    ], styles))
    return s


# ---------------------------------------------------------------------------
# LESSON 8 -- Spark and SparkSQL
# ---------------------------------------------------------------------------
def lesson8(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "1. What is Spark? Cluster anatomy",
        "2. RDDs -- definition and creation",
        "3. Transformations vs actions (laziness)",
        "4. Must-know APIs + WordCount",
        "5. map vs flatMap vs mapValues; reduceByKey",
        "6. Persistence / storage levels",
        "7. Closures; passing functions",
        "8. SparkSQL -- DataFrame / Dataset",
        "9. Self-check + cram sheet",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    s.append(Paragraph("1. What is Spark?", styles["h1"]))
    s.append(Paragraph(
        "Apache Spark = fast general-purpose cluster compute with APIs in Java, Scala, "
        "Python, R. Higher-level tools: Spark SQL, MLlib, GraphX, Streaming.",
        styles["body"]))
    s.append(Paragraph("Cluster mode", styles["h2"]))
    s.extend(bullets([
        "<b>Driver</b>: runs main(), creates <b>SparkContext</b> (or SparkSession).",
        "Connects to a <b>cluster manager</b> (standalone / Mesos / YARN) for resources.",
        "Acquires <b>executors</b> on worker nodes (run tasks + store data).",
        "Ships app code to executors; SparkContext sends tasks to run.",
    ], styles))

    s.append(Paragraph("2. RDD -- Resilient Distributed Dataset", styles["h1"]))
    s.extend(bullets([
        "<b>Resilient:</b> fault-tolerant + <b>immutable</b>.",
        "<b>Distributed:</b> split into partitions across nodes.",
        "<b>Dataset:</b> collection of records (any serializable objects).",
        "Create via <b>parallelize</b> a local collection, or load HDFS with textFile.",
    ], styles))
    s.append(code_block(
        """val data = Array(1, 2, 3, 4, 5)
val distData = sc.parallelize(data)
val lines = sc.textFile("README.md")   // HadoopRDD""",
        styles))

    s.append(Paragraph("3. Transformations vs actions", styles["h1"]))
    s.append(simple_table([
        ["Kind", "What it does", "When computed"],
        ["Transformation", "Creates a new RDD from an existing one",
         "Lazy -- records lineage only"],
        ["Action", "Computes a result -> driver or storage",
         "Triggers the whole lineage"],
    ], col_widths=[1.3 * inch, 2.6 * inch, 2.7 * inch]))
    s.append(Spacer(1, 6))
    s.extend(bullets([
        "Default: transformed RDDs recomputed when an action runs (unless persisted).",
        "Laziness enables optimization and recovery of lost partitions via lineage.",
        "You can chain transformations; you cannot chain Spark actions "
        "(collect() returns Array -- then Scala foreach).",
    ], styles))
    s.append(callout(
        "reduceByKey is a <b>transformation</b> (returns an RDD). collect / reduce / "
        "saveAsTextFile / count are <b>actions</b>.",
        styles, "exam"))

    s.append(Paragraph("4. WordCount + common APIs", styles["h1"]))
    s.append(code_block(
        """val textFile = sc.textFile("hdfs://...")
val counts = textFile.flatMap(line => line.split(" "))
                     .map(word => (word, 1))
                     .reduceByKey(_ + _)
counts.saveAsTextFile("hdfs://...")
// reduceByKey = transformation; saveAsTextFile = action""",
        styles))
    s.append(Paragraph(
        "<b>Transformations:</b> map, mapValues, filter, flatMap, sample, union, distinct, "
        "groupByKey, reduceByKey, sortByKey, join, cogroup, cartesian.<br/>"
        "<b>Actions:</b> reduce, collect, count, first, take, takeSample, saveAsTextFile, "
        "countByKey, countByValue, foreach (Spark).",
        styles["body"]))

    s.append(Paragraph("5. map / flatMap / mapValues / averages", styles["h1"]))
    s.append(code_block(
        """map:     1->1     input.map(x => x*x)
flatMap: 1->many  must return a Seq; flattens into one RDD
         numbers.flatMap(x => List(x*x, x*x*x))  // OK
         numbers.flatMap(x => x*x)               // ERROR

mapValues: on (K,V) pairs -- transform V only, keep K
val mapped = rdd1.mapValues(mark => (mark, 1))
val reduced = mapped.reduceByKey((x,y) => (x._1+y._1, x._2+y._2))
// then map/mapValues to total/count -> averages

Set ops: union, intersection, subtract, distinct (costly), cartesian""",
        styles))
    s.append(Paragraph("reduce action example", styles["h2"]))
    s.append(code_block(
        """val sum = numbers.reduce((x, y) => x + y)
// more evens or odds?
sc.parallelize(List(7,8,9,10,12))
  .map(x => if (x%2==0) 1 else -1).reduce(_+_)""",
        styles))

    s.append(Paragraph("6. Persistence", styles["h1"]))
    s.append(Paragraph(
        "cache()/persist() keeps partitions in memory (or disk) across actions -- often "
        "10x+ faster. Fault-tolerant: lost partitions recomputed from lineage.",
        styles["body"]))
    s.append(simple_table([
        ["Level", "Behavior"],
        ["MEMORY_ONLY", "Deserialized JVM objects (default); uncached parts recompute"],
        ["MEMORY_AND_DISK", "Spill extras to disk"],
        ["MEMORY_ONLY_SER", "Serialized -- denser, more CPU"],
        ["MEMORY_AND_DISK_SER", "Serialized + spill"],
        ["DISK_ONLY", "Disk only"],
        ["*_2", "Replicate each partition on 2 nodes"],
    ], col_widths=[2.0 * inch, 4.6 * inch]))

    s.append(Paragraph("7. Closures and passing functions", styles["h1"]))
    s.append(Paragraph(
        "A closure uses variables from the enclosing scope (free variables). Spark ships "
        "closures to executors -- be careful with mutable outer state. Pass inline functions, "
        "method references, or static functions into map/reduceByKey/etc.",
        styles["body"]))

    s.append(Paragraph("8. SparkSQL -- DataFrame / Dataset", styles["h1"]))
    s.extend(bullets([
        "Trend: use Datasets/DataFrames more, raw RDDs less (better performance).",
        "Spark 2+: <b>SparkSession</b> (not only SparkContext). Stop the session when done.",
        "DataFrame = Dataset of Rows: schema, SQL queries, JSON/Hive/JDBC.",
        "RDD to Dataset via .toDS() (with implicits).",
    ], styles))
    s.append(code_block(
        """val spark = SparkSession.builder.appName("PopularItems")
    .master("local[*]").getOrCreate()
val lines = spark.sparkContext.textFile("../file.txt").map(x => x.split("\\t"))
import spark.implicits._
val myDS = lines.toDS()
val topIDs = myDS.groupBy("myID").count().orderBy(desc("count")).cache()
topIDs.show()
val top10 = topIDs.take(10)
spark.stop()""",
        styles))

    s.append(Paragraph("9. Self-check quiz", styles["h1"]))
    qs = [
        ("Q1. Is RDD mutable?", "No -- immutable; transforms create new RDDs."),
        ("Q2. Is reduceByKey an action?", "No -- transformation."),
        ("Q3. Why lazy transforms?", "Optimize plans + recompute lost partitions from lineage."),
        ("Q4. map vs flatMap?", "map 1->1; flatMap 1->0..n then flatten."),
        ("Q5. Driver vs executor?", "Driver runs main/SparkContext; executors run tasks and hold data."),
        ("Q6. Default persist level?", "MEMORY_ONLY."),
    ]
    for q, a in qs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer:</b> {a}", styles["body"]))

    s.append(Paragraph("Cram sheet -- Lesson 8", styles["h1"]))
    s.extend(bullets([
        "Driver + SparkContext/Session -> cluster manager -> executors/tasks.",
        "RDD = resilient, distributed, immutable dataset; parallelize or textFile.",
        "Transforms lazy; actions trigger; reduceByKey = transform.",
        "WordCount: flatMap -> map(_,1) -> reduceByKey(_+_) -> save.",
        "flatMap returns Seq; mapValues keeps keys; persist for reuse.",
        "SparkSQL: SparkSession, DataFrame/Dataset, SQL + better perf than raw RDD.",
    ], styles))
    return s


# ---------------------------------------------------------------------------
# MASTER CHEAT SHEET
# ---------------------------------------------------------------------------
def master(styles):
    s = []
    s.append(Paragraph("Ultimate Exam Cram — All Lessons", styles["h1"]))
    s.append(
        Paragraph(
            "Read Lessons 1–8 study guides first. Use this sheet for last-minute recall.",
            styles["body"],
        )
    )

    s.append(Paragraph("Lesson 1 — Big Data & HDFS", styles["h2"]))
    s.extend(
        bullets(
            [
                "4 V’s + values; unstructured ≫ structured; ZB-scale growth (~10× in 7 years).",
                "Scale-out; failures ≈ N/MTBF per day; move compute to data; sequential I/O.",
                "Hadoop 1 = HDFS + MapReduce; JT/TT 1.x only.",
                "HDFS: large files, streaming, WORM, commodity, replication; bad for low-latency / "
                "many small files / multi-writer.",
                "NN metadata (SPoF 1.x); DN blocks; Secondary NN ≠ failover; client reads DN directly.",
                "Block ~128 MB; input-split drives #mappers; map() per record.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 2 — MapReduce & YARN", styles["h2"]))
    s.extend(
        bullets(
            [
                "map (k1,v1)→[(k2,v2)]; reduce (k2,[v2])→[(k3,v3)].",
                "Mapper per split; shuffle = partition + move + group/sort.",
                "Default partition abs(hash(key))%R; keys sorted per reducer only.",
                "WordCount Emit(t,1)/sum; map-only OK; no mapless reduce.",
                "YARN: RM+NM+containers; FIFO/Capacity/Fair; HA NN + Federation.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 3 — Local aggregation", styles["h2"]))
    s.extend(
        bullets(
            [
                "Shuffle cost dominates → in-mapper combining.",
                "initialize/map/close; one key one emit; O(1) value size.",
                "Better than combiner (control + fewer emissions); watch memory/flush.",
                "Mean needs (sum,count); avg-of-avg wrong; need assoc+commute for naive combine.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 4 — Pairs & Stripes", styles["h2"]))
    s.extend(
        bullets(
            [
                "Event + Window → co-occurrence matrix m_ij.",
                "Pairs ((u,v),1); Stripes (u, map); same counts, different tradeoffs.",
                "Partition on u for pair keys; sort by u then v.",
                "Absolute = raw counts; relative = count / row total (needs u locality).",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 5 — Order inversion & secondary sort", styles["h2"]))
    s.extend(
        bullets(
            [
                "Relative: stripes divide by sum; pairs Emit (u,*) + (u,v); * first; partition on u.",
                "Order inversion = aggregate before parts in one job.",
                "Value-to-key conversion sorts values in Hadoop; negate for descending.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 6 — Inverted index & PageRank", styles["h2"]))
    s.extend(
        bullets(
            [
                "Postings (docId,tf); MR Emit((t,n),tf); d-gaps; varInt / Simple-9 / Elias-γ.",
                "PageRank init 1/n; iterate with previous ranks only.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 7 — Bayes", styles["h2"]))
    s.extend(
        bullets(
            [
                "argmax pc Pc(x); Bayes; total prob; E/Var; indep/cov/corr.",
                "corr = cov/(sx sy) in [-1,1]; scale-free strength.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Lesson 8 — Spark", styles["h2"]))
    s.extend(
        bullets(
            [
                "Driver/executors; RDD immutable; lazy transforms vs actions.",
                "reduceByKey = transform; flatMap flattens; persist; SparkSession/DF/DS.",
            ],
            styles,
        )
    )

    s.append(Paragraph("Formulas to memorize", styles["h2"]))
    s.append(code_block(
        """Cluster failures/day ≈ N_servers / MTBF_days

Read time ≈ data_size / (machines × disks_per_machine × MB_per_sec)

getPartition(k) = abs(k.hashCode()) % numReducers
getPartition((u,v)) = abs(u.hashCode()) % numReducers   # pairs / relative freq

mean = total_sum / total_count
     ≠ mean(local_means)

f(u,v) = count(u,v) / sum_v' count(u,v')
P(A|B)=P(A)P(B|A)/P(B);  P(B)=P(A)P(B|A)+P(A')P(B|A')
Var=E(X^2)-μ^2;  Elias-γ(10)=1110010""",
        styles,
    ))

    s.append(Paragraph("Algorithm fingerprints", styles["h2"]))
    s.append(code_block(
        """WordCount:           Emit(t,1) → sum
WordCount in-mapper: H[t]++ in map; Emit in close
Average basic:       Emit(u,t) → sum/count
Average in-mapper:   H[u]=(sum,cnt); Emit pairs; reduce sums both
Pairs co-occur:      Emit((u,v),1) → sum
Stripes co-occur:    Emit(u,H) → elementwise add H
Pairs + order inv:   Emit((u,v),1) & ((u,*),1) → sum then s/sum
InvIndex:            Emit((t,docId),tf) → postings list
Spark WC:            flatMap.split.map(_,1).reduceByKey(_+_).save""",
        styles,
    ))
    return s


def mock_exam(styles):
    s = []
    s.append(Paragraph("Table of Contents", styles["h1"]))
    for item in [
        "Part A — Coding / algorithm questions",
        "Part B — True / False",
        "Part C — Multiple choice (single & multi-select)",
        "Quick answer key",
    ]:
        s.append(Paragraph(item, styles["toc"]))
    s.append(PageBreak())

    # ----- Part A -----
    s.append(Paragraph("Part A — Coding / algorithm questions", styles["h1"]))

    s.append(Paragraph("Q1. Word-suggestion co-occurrence matrix (window size 3)", styles["h2"]))
    s.append(
        Paragraph(
            "Build a MapReduce program for next-word suggestion. Each key is a word pair "
            "(w1, w2); the value is the list of words that immediately follow that pair, with "
            "frequencies. Ignore the first word of each line; begin after the second word. "
            "Use window size 3: triplets (w1, w2, w3) where (w1, w2) is context and w3 is the "
            "suggestion. Text is already lowercased / depunctuated; tokenize on whitespace.",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Example input:</b> I love Big Data and I love Big Data Technology",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Expected mapper ideas:</b> (love,big)→data, (big,data)→and, …, "
            "(love,big)→data, (big,data)→technology",
            styles["body"],
        )
    )
    s.append(
        Paragraph(
            "<b>Expected reducer ideas:</b> (love,big) data:2 ; (big,data) and:1, technology:1 ; …",
            styles["body"],
        )
    )
    s.append(Paragraph("Mapper", styles["h3"]))
    s.append(code_block(
        """class Mapper
    method Map(lineId, line)
        words = tokenize(line) on whitespace
        // Ignore first word; need length >= 4 for at least one triplet
        if length(words) < 4 then return

        for i = 1 to length(words) - 3 do
            w1 = words[i]
            w2 = words[i + 1]
            w3 = words[i + 2]
            Emit( (w1, w2), w3 )""",
        styles,
    ))
    s.append(Paragraph("Reducer", styles["h3"]))
    s.append(code_block(
        """class Reducer
    method Reduce(Pair(w1, w2), words [w3a, w3b, …])
        H = new AssociativeArray()   // nextWord → count
        for all w in words do
            H{w} = H{w} + 1
        Emit( (w1, w2), H )
        // e.g. (love, big) → {data: 2}
        //      (big, data) → {and: 1, technology: 1}""",
        styles,
    ))
    s.append(
        callout(
            "Sliding window of 3 over the line after dropping the first token. Key = context "
            "pair; reducer builds a frequency stripe of suggested next words.",
            styles,
        )
    )

    s.append(Paragraph("Q2. Pairs absolute frequency + in-mapper combining", styles["h2"]))
    s.append(
        Paragraph(
            "Improve the Lesson 4 Pairs approach for absolute co-occurrence frequencies by "
            "adding in-mapper combining. Include mapper and reducer pseudocode.",
            styles["body"],
        )
    )
    s.append(Paragraph("[7] Mapper", styles["h3"]))
    s.append(code_block(
        """class Mapper
    method initialize()
        H = new AssociativeArray()   // Pair(u,v) → count

    method Map(docid a, doc d)
        for all term u in record r do
            for all term v in Window(u) do
                H{(u, v)} = H{(u, v)} + 1
                // do not Emit here

    method close()
        for all Pair(u, v) in H do
            Emit( (u, v), H{(u, v)} )""",
        styles,
    ))
    s.append(Paragraph("[3] Reducer", styles["h3"]))
    s.append(code_block(
        """class Reducer
    method Reduce(Pair(u, v), counts [c1, c2, …])
        s = 0
        for all c in counts do
            s = s + c
        Emit( (u, v), s )""",
        styles,
    ))
    s.append(
        callout(
            "Addition is associative/commutative → safe local combine. One key, one emit per "
            "mapper (per split); value stays O(1) integer. Reducer unchanged in spirit (sum).",
            styles,
            "exam",
        )
    )

    s.append(PageBreak())

    # ----- Part B -----
    s.append(Paragraph("Part B — True / False", styles["h1"]))
    tfs = [
        (
            "T1. Google’s idea of “Scale out” is when you use external resources in your "
            "company to improve performance (like using the Cloud).",
            "False",
            "Scale out = many low-cost commodity servers, not scale-up with a few expensive "
            "machines, and not “use the cloud.”",
        ),
        (
            "T2. HDFS is logically one file system. So we can read only one file at a time.",
            "False",
            "Logically one FS, but reads proceed in parallel across machines/blocks.",
        ),
        (
            "T3. HDFS is a file system designed for storing very large files with streaming "
            "data access patterns. HDFS runs on clusters of very expensive high-end hardware.",
            "False",
            "First sentence is true; second is false — HDFS runs on commodity hardware.",
        ),
        (
            "T4. Mappers’ results are sent to Reducers. But at the same time, the Mapper does "
            "not know any of the reducers that will get the results.",
            "True",
            "Mapper emits pairs; framework partitioner + shuffle choose the reducer.",
        ),
        (
            "T5. In HDFS a file that is smaller than a single block occupies a single block.",
            "True",
            "It is stored as one block, but it does not consume a full block’s worth of disk "
            "(e.g. 1 MB file with 128 MB blocks uses ~1 MB on disk).",
        ),
        (
            "T6. Name Node is responsible for managing filesystem namespace.",
            "True",
            "NameNode owns the namespace tree and file/block metadata.",
        ),
        (
            "T7. If your MapReduce Program does not have reducers, there will not be any "
            "output. (Having no Reducers means you do not write a reducer.)",
            "False",
            "Map-only jobs write mapper output directly to disk (often one file per mapper).",
        ),
        (
            "T8. A record is how you store data in HDFS.",
            "False",
            "HDFS stores files as blocks. Records are a MapReduce processing unit.",
        ),
        (
            "T9. There is one Application Master process per client job.",
            "True",
            "YARN starts one ApplicationMaster per submitted application/job.",
        ),
        (
            "T10. When using the in-mapper combiner technique in a word count algorithm, it "
            "is theoretically impossible for a single mapper to produce: (Hello,1) (Hello,2) "
            "(Hi,3).",
            "True",
            "In-mapper combining aggregates locally before emit (one key, one emit). Hello "
            "would be combined into a single pair such as (Hello,3), not two Hello lines.",
        ),
        (
            "T11. Local aggregation helps achieve some combining between two DataNodes.",
            "False",
            "Local aggregation happens inside one mapper on one node, before the shuffle.",
        ),
        (
            "T12. The co-occurrence matrix is always a rectangular matrix.",
            "False",
            "It is a square n × n matrix (n = number of events).",
        ),
    ]
    for q, ans, why in tfs:
        s.append(Paragraph(q, styles["h3"]))
        s.append(Paragraph(f"<b>Answer: {ans}</b> — {why}", styles["body"]))

    s.append(PageBreak())

    # ----- Part C -----
    s.append(Paragraph("Part C — Multiple choice", styles["h1"]))

    s.append(
        Paragraph(
            "M1. Select all that is absolutely true for a typical MapReduce program:",
            styles["h3"],
        )
    )
    for line in [
        "A. There must be a reduce method present in a MapReduce program.",
        "B. There must be initial input given for the MapReduce program to run.",
        "C. Map method output Key and Value types must match the input Key and Value "
        "types of the Reduce method.",
        "D. The return type of the reduce method must match the input list type of the "
        "map method.",
        "E. There must be a combiner method present in a MapReduce program.",
    ]:
        s.append(Paragraph(line, styles["bullet"]))
    s.append(
        Paragraph(
            "<b>Answer: B and C</b> — A false (map-only allowed). D false (output types may "
            "differ from map input). E false (combiner optional).",
            styles["body"],
        )
    )

    s.append(
        Paragraph(
            "M2. A data center has a cluster of 45,000 servers, each with MTBF of 450 days. "
            "Assuming independent failures, expected failure rate for the cluster?",
            styles["h3"],
        )
    )
    for line in [
        "A. 45 machines per day",
        "B. 100 machines per day",
        "C. 10 machines per day",
        "D. 450 machines per day",
    ]:
        s.append(Paragraph(line, styles["bullet"]))
    s.append(
        Paragraph(
            "<b>Answer: B</b> — failures/day ≈ N / MTBF = 45,000 / 450 = 100.",
            styles["body"],
        )
    )

    s.append(
        Paragraph(
            "M3. HDFS is Not suitable for: (select all that apply)",
            styles["h3"],
        )
    )
    for line in [
        "A. Many very cheap machines.",
        "B. Systems with a lot of faults in machines.",
        "C. Very large data sets.",
        "D. Lots of small files.",
        "E. Low-latency data access.",
        "F. Write once read many times.",
        "G. Multiple writes at arbitrary offsets.",
    ]:
        s.append(Paragraph(line, styles["bullet"]))
    s.append(
        Paragraph(
            "<b>Answer: D, E, G</b> — HDFS is built for commodity HW, faults, large data, "
            "and WORM. Bad fit for many small files, low latency, and multi-writer/arbitrary "
            "offset updates.",
            styles["body"],
        )
    )

    s.append(Paragraph("Quick answer key", styles["h1"]))
    s.append(
        Paragraph(
            "Q1 Mapper Emit((w1,w2), w3) after skipping first token; Reducer frequency map H. "
            "Q2 In-mapper H{(u,v)}++ then Emit in close; Reducer sums. "
            "T1 F · T2 F · T3 F · T4 T · T5 T · T6 T · T7 F · T8 F · T9 T · T10 T · T11 F · "
            "T12 F · M1 B,C · M2 B · M3 D,E,G",
            styles["callout"],
        )
    )
    return s


def main():
    build_pdf(
        "Mock_Exam_Review.pdf",
        "CS522 Mock Exam Review",
        "Coding + True/False + Multiple Choice — with full answers",
        mock_exam,
    )
    build_pdf(
        "Lesson_1_Ultimate_Study_Guide.pdf",
        "Lesson 1 — Ultimate Study Guide",
        "Introduction to Big Data & HDFS (Weeks 1–2)",
        lesson1,
    )
    build_pdf(
        "Lesson_2_Ultimate_Study_Guide.pdf",
        "Lesson 2 — Ultimate Study Guide",
        "MapReduce Basics & YARN (Week 3)",
        lesson2,
    )
    build_pdf(
        "Lesson_3_Ultimate_Study_Guide.pdf",
        "Lesson 3 — Ultimate Study Guide",
        "Local Aggregation & In-Mapper Combining (Weeks 4–5)",
        lesson3,
    )
    build_pdf(
        "Lesson_4_Ultimate_Study_Guide.pdf",
        "Lesson 4 — Ultimate Study Guide",
        "Pairs, Stripes & Co-occurrence (Weeks 6–7)",
        lesson4,
    )
    build_pdf(
        "Lesson_4_Quiz_Bank.pdf",
        "Lesson 4 — Quiz Bank",
        "Co-occurrence, Windows, Pairs & Stripes — MCQ / T-F / short answer",
        lesson4_quiz_only,
    )
    build_pdf(
        "Lesson_5_Ultimate_Study_Guide.pdf",
        "Lesson 5 — Ultimate Study Guide",
        "Order Inversion & Secondary Sorting (Week 9)",
        lesson5,
    )
    build_pdf(
        "Lesson_6_Ultimate_Study_Guide.pdf",
        "Lesson 6 — Ultimate Study Guide",
        "Inverted Indexing, Compression & PageRank (Weeks 10–11)",
        lesson6,
    )
    build_pdf(
        "Lesson_7_Ultimate_Study_Guide.pdf",
        "Lesson 7 — Ultimate Study Guide",
        "Bayes Classifier & Probability Foundations (Weeks 12–13)",
        lesson7,
    )
    build_pdf(
        "Lesson_8_Ultimate_Study_Guide.pdf",
        "Lesson 8 — Ultimate Study Guide",
        "Spark, RDDs & SparkSQL (Week 14)",
        lesson8,
    )
    build_pdf(
        "CS522_Master_Exam_Cram.pdf",
        "CS522 Master Exam Cram",
        "Lessons 1–8 — last-minute recall",
        master,
    )


if __name__ == "__main__":
    main()
