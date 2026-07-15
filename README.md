# Java Code Clone Detection — Mini Project

A small project that automatically detects code clones (duplicated or
functionally equivalent code) in Java, using three different unsupervised
similarity measures — no labeled training data required.

## What This Project Does

Given two Java methods, the project compares them using three different
techniques and decides whether they are clones:

1. **Jaccard Similarity** — tokenizes each method and compares the overlap
   of shared tokens against total unique tokens.
2. **AST Similarity** — parses each method into an Abstract Syntax Tree and
   compares their structure, catching clones that look different in text
   but are structurally similar.
3. **Output Analysis** — actually compiles and runs both methods with the
   same input, then compares their real output. This catches semantic
   clones even when the code looks completely different in text and
   structure.

Each method applies a similarity threshold to decide whether a pair should
be classified as a clone, then evaluates performance (Accuracy, Precision,
Recall, F-measure) against a labeled dataset of Java method pairs.

## Bug Fixed

While building this, I found that the "non-plagiarized" classification check
was accidentally counted twice for the same file, which artificially
inflated the accuracy. After fixing this (each file is now counted exactly
once), the results below reflect the corrected, honest evaluation.

## Project Structure

```
.
├── clone_detection_base.py            # Dataset loading + metrics calculation (shared)
├── jaccard_clone_detector.py          # Method 1: Jaccard token similarity
├── ast_clone_detector.py              # Method 2: AST structural similarity
├── output_analysis_clone_detector.py  # Method 3: Runtime output comparison
├── IR-Plag-Dataset/                   # Labeled Java method pairs
└── README.md
```

All three detectors share the same `CloneDetectionExperiment` base class,
which handles walking through the dataset and computing metrics. Each
detector only needs to define its own `compute_similarity()` method.

## Setup and Running

**Requirements:**
- Python 3.8+
- `javalang` package, needed only for the AST method:
  ```bash
  pip install javalang
  ```
- A full Java Development Kit (JDK), needed only for the Output Analysis
  method, since it compiles and runs Java code (`javac` and `java` must both
  be available on PATH). The Jaccard and AST methods do not require Java to
  be installed.

**Running each method:**

```bash
git clone https://github.com/sahri16/Java-Code-Clone-Detection
cd Java-Code-Clone-Detection

python jaccard_clone_detector.py
python ast_clone_detector.py
python output_analysis_clone_detector.py
```

Each script prints its best threshold along with Accuracy, Precision,
Recall, and F-measure.

## Results

| Method | Best Threshold | Accuracy | Precision | Recall | F-measure |
|---|---|---|---|---|---|
| Jaccard Similarity | 0.3 | 0.78 | 0.81 | 0.92 | 0.87 |
| AST Similarity | 0.1 | 0.77 | 0.77 | 1.00 | 0.87 |
| Output Analysis | 0.941 | * | * | * | * |

*Output Analysis requires a full JDK to run and produce results; run it
locally to fill in these values.

**Observation:** Jaccard and AST achieve similar F-measure (0.87), but with
different trade-offs — AST has perfect recall (catches every real clone)
but slightly lower precision, meaning it also flags a few non-clones
incorrectly. Jaccard is more balanced between precision and recall, and is
also the fastest method since it only compares token sets rather than
parsing code structure.

## Dataset Credit

This project uses the **IR-Plag-Dataset**, created by Oscar Karnalim.
Source: https://github.com/oscarkarnalim/sourcecodeplagiarismdataset

## Author

Sahrish Anfal