# Java Code Clone Detection — Mini Project

A small project that automatically detects code clones (duplicated or
functionally equivalent code) in Java, using an unsupervised similarity
measure — no labeled training data required.

## What This Project Does

Given two Java methods, the project:

1. **Tokenizes** each method (removes comments/whitespace, splits code into
   words/symbols).
2. **Computes Jaccard similarity**: the number of tokens shared by both
   methods, divided by the total number of unique tokens across both.
3. **Applies a threshold** to decide whether the pair should be classified
   as a clone.
4. **Evaluates performance** (Accuracy, Precision, Recall, F-measure) against
   a labeled dataset of Java method pairs.

## Bug Fixed

While building this, I found that the "non-plagiarized" classification check
was accidentally counted twice for the same file, which artificially
inflated the accuracy. After fixing this (each file is now counted exactly
once), the results below reflect the corrected, honest evaluation.

## Project Structure

```
.
├── clone_detection_base.py     # Dataset loading + metrics calculation
├── jaccard_clone_detector.py   # Jaccard similarity clone detector
├── IR-Plag-Dataset/            # Labeled Java method pairs
└── README.md
```

## Setup and Running

**Requirements:** Python 3.8+ (no external packages needed)

```bash
git clone https://github.com/sahri16/-Java-Code-Clone-Detection
cd -Java-Code-Clone-Detection
python jaccard_clone_detector.py
```

This will run the detector against the dataset and print the best threshold
along with Accuracy, Precision, Recall, and F-measure.

## Results

| Metric | Value |
|---|---|
| Best threshold | 0.3 |
| Accuracy | 0.78 |
| Precision | 0.81 |
| Recall | 0.92 |
| F-measure | 0.87 |

## Dataset Credit

This project uses the **IR-Plag-Dataset**, created by Oscar Karnalim.
Source: https://github.com/oscarkarnalim/sourcecodeplagiarismdataset

## Author

Sahrish Anfal