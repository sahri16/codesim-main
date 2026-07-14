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
# Clone the repository
git clone https://github.com/jorge-martinez-gil/codesim.git
cd codesim

# Install Python dependencies
pip install -r requirements.txt
```

### Dataset Setup

The repository uses the IR-Plag dataset, which is already included in the `SA-Dataset/` directory.

**Dataset Credits**: Created by Oscar Karnalim  
**Source**: https://github.com/oscarkarnalim/sourcecodeplagiarismdataset

### Running Individual Methods

Each similarity measure has its own script. Run any method:

```bash
# Example 1: Run Jaccard similarity (fastest method)
python java-sim-jaccard-opt.py

# Example 2: Run Output Analysis (best accuracy)
python java-sim-exec-opt.py

# Example 3: Run AST-based comparison
python java-sim-ast-opt.py
```

### Running All Methods (Benchmark)

```bash
# Run comprehensive benchmark
python main.py

# The script will:
# 1. Process all Java files in SA-Dataset
# 2. Apply each similarity measure
# 3. Find optimal thresholds
# 4. Generate performance report
```

### Using as a Library

```python
from java_sim_jaccard_opt import compute_jaccard_similarity

# Compare two Java code snippets
code1 = """
public class Example {
    public int add(int a, int b) {
        return a + b;
    }
}
"""

code2 = """
public class Sample {
    public int sum(int x, int y) {
        return x + y;
    }
}
"""

similarity_score = compute_jaccard_similarity(code1, code2)
print(f"Similarity: {similarity_score:.2f}")

# Determine if it's a clone (using optimal threshold)
is_clone = similarity_score > 0.75  # Threshold from optimization
print(f"Is clone: {is_clone}")
```

## 🔍 Similarity Measures Explained

### 1. Text-Based Methods

These methods treat code as text and compare character/token sequences.

#### Levenshtein Distance (`java-sim-lev-opt.py`)
- **What it does**: Counts minimum edits to transform one code into another
- **Best for**: Detecting minor code modifications
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Moderate

#### Longest Common Subsequence (`java-sim-lcs-opt.py`)
- **What it does**: Finds longest matching sequence of characters
- **Best for**: Identifying core similarities despite reordering
- **Speed**: ⚡⚡ Fast
- **Accuracy**: Low (not recommended)

#### Fuzzy Matching (`java-sim-fuzz-opt.py`)
- **What it does**: Uses fuzzy string matching algorithms
- **Best for**: Handling typos and minor variations
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good

### 2. Token-Based Methods

These methods analyze code at the token/word level.

#### Bag-of-Words (`java-sim-bow-opt.py`, `java-sim-bow2-opt.py`)
- **What it does**: Treats code as collection of tokens
- **Best for**: Comparing overall code vocabulary
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good

#### Jaccard Similarity (`java-sim-jaccard-opt.py`) ⭐
- **What it does**: Compares token set overlap
- **Best for**: Fast, accurate clone detection
- **Speed**: ⚡⚡⚡⚡ Extremely fast (2ms!)
- **Accuracy**: Excellent (0.87 F-measure)

#### TF-IDF (`java-sim-tdf-opt.py`)
- **What it does**: Weights tokens by frequency
- **Best for**: Identifying important code patterns
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good

#### N-Grams (`java-sim-ngrams-opt.py`)
- **What it does**: Compares sequences of N consecutive tokens
- **Best for**: Detecting code structure similarity
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good with low recall

### 3. Fingerprint-Based Methods

These use hashing to create compact code representations.

#### Winnowing (`java-sim-winn-opt.py`) ⭐
- **What it does**: Selects representative hash values
- **Best for**: Scalable clone detection
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Excellent (0.88 F-measure)

#### Rabin-Karp (`java-sim-rk-opt.py`)
- **What it does**: Rolling hash for substring matching
- **Best for**: Finding exact substring clones
- **Speed**: ⚡⚡ Moderate
- **Accuracy**: Good (0.88 F-measure)

#### Rolling Hash (`java-sim-hash-opt.py`)
- **What it does**: Efficient hash-based comparison
- **Best for**: High precision requirements
- **Speed**: ⚡ Slow
- **Accuracy**: High precision, low recall

#### Perceptual Hash (`java-sim-image-opt.py`)
- **What it does**: Converts code to image, then compares
- **Best for**: Novel structural comparison
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good

### 4. Structural Methods

These analyze code structure using ASTs or graphs.

#### Abstract Syntax Tree (`java-sim-ast-opt.py`)
- **What it does**: Compares code syntax trees
- **Best for**: Language-aware comparison
- **Speed**: ⚡⚡ Moderate
- **Accuracy**: Good (0.78 F-measure)

#### Program Dependence Graph (`java-sim-pdg-opt.py`)
- **What it does**: Analyzes data and control dependencies
- **Best for**: Semantic clone detection
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Moderate

#### Graph Matching (`java-sim-graph-opt.py`)
- **What it does**: Compares code as graphs
- **Best for**: Structural pattern matching
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Moderate with low recall

### 5. Semantic Methods

These understand code meaning and behavior.

#### Output Analysis (`java-sim-exec-opt.py`) 🏆
- **What it does**: Compares program execution outputs
- **Best for**: Detecting semantic clones
- **Speed**: ⚡ Slow (requires execution)
- **Accuracy**: Excellent (0.94 accuracy, 0.90 F-measure)

#### Function Calls (`java-sim-fcall-opt.py`)
- **What it does**: Compares API usage patterns
- **Best for**: Detecting similar functionality
- **Speed**: ⚡⚡⚡⚡ Extremely fast
- **Accuracy**: Good (0.84 F-measure)

#### Comment Similarity (`java-sim-comments-opt.py`)
- **What it does**: Analyzes code comments
- **Best for**: Understanding developer intent
- **Speed**: ⚡ Slow
- **Accuracy**: Good (perfect recall)

#### Semantic Clone (`java-sim-semclone-opt.py`)
- **What it does**: Combines multiple semantic features
- **Best for**: Multi-aspect clone detection
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good

#### Semdiff (`java-sim-semdiff-opt.py`)
- **What it does**: Semantic differencing
- **Best for**: Finding functional differences
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Moderate

#### Metrics Comparison (`java-sim-metrics-opt.py`)
- **What it does**: Compares code complexity metrics
- **Best for**: Quality-based similarity
- **Speed**: ⚡⚡⚡ Very fast
- **Accuracy**: Good (perfect recall)

### 6. Deep Learning Methods

#### CodeBERT (`java-sim-codebert-opt.py`)
- **What it does**: Uses pre-trained transformer model
- **Best for**: Research experiments
- **Speed**: ⚡ Very slow
- **Accuracy**: Moderate (needs fine-tuning)
- **Note**: Used without recalibration in this study

## 📁 Repository Structure

```
codesim/
├── README.md                           # This file
├── LICENSE                             # MIT License
├── citation.cff                        # Citation metadata
├── requirements.txt                    # Python dependencies
├── main.py                             # Run all benchmarks
│
├── SA-Dataset/                    # Dataset directory
│   ├── original/                       # Original source files
│   ├── plagiarized/                    # Plagiarized versions
│   └── metadata.csv                    # Ground truth labels
│
├── java-sim-jaccard-opt.py            # Jaccard similarity ⚡ FASTEST
├── java-sim-exec-opt.py               # Output analysis 🏆 BEST ACCURACY
├── java-sim-winn-opt.py               # Winnowing algorithm
├── java-sim-ast-opt.py                # AST comparison
├── java-sim-bow-opt.py                # Bag-of-words
├── java-sim-bow2-opt.py               # Bag-of-words variant
├── java-sim-codebert-opt.py           # CodeBERT embeddings
├── java-sim-comments-opt.py           # Comment similarity
├── java-sim-fcall-opt.py              # Function call patterns
├── java-sim-fuzz-opt.py               # Fuzzy string matching
├── java-sim-graph-opt.py              # Graph-based comparison
├── java-sim-hash-opt.py               # Rolling hash
├── java-sim-image-opt.py              # Perceptual hashing
├── java-sim-lcs-opt.py                # Longest common subsequence
├── java-sim-lev-opt.py                # Levenshtein distance
├── java-sim-metrics-opt.py            # Metrics comparison
├── java-sim-ngrams-opt.py             # N-gram analysis
├── java-sim-pdg-opt.py                # Program dependence graph
├── java-sim-rk-opt.py                 # Rabin-Karp algorithm
├── java-sim-semclone-opt.py           # Semantic clone detection
├── java-sim-semdiff-opt.py            # Semantic differencing
├── java-sim-tdf-opt.py                # TF-IDF
├── java-sim-winn2-opt.py              # Winnowing variant

```

## 🔧 Advanced Usage

### Custom Dataset

To use your own Java dataset:

```python
import os
from java_sim_jaccard_opt import process_files

# Prepare your dataset
original_dir = "path/to/original/code"
clone_dir = "path/to/cloned/code"

# Process files
results = process_files(original_dir, clone_dir)

# Analyze results
for pair, similarity in results.items():
    print(f"{pair}: {similarity:.3f}")
```

### Adjusting Thresholds

Each script automatically finds optimal thresholds, but you can customize:

```python
# In any java-sim-*-opt.py script, modify:
CUSTOM_THRESHOLD = 0.80  # Your preferred threshold

# Then compare:
if similarity > CUSTOM_THRESHOLD:
    print("Clone detected!")
else:
    print("Not a clone")
```

### Combining Multiple Methods

For best results, combine multiple approaches:

```python
from java_sim_jaccard_opt import compute_jaccard_similarity
from java_sim_ast_opt import compute_ast_similarity
from java_sim_fcall_opt import compute_fcall_similarity

def ensemble_detection(code1, code2):
    """Combine multiple methods for robust detection"""
    
    jaccard_sim = compute_jaccard_similarity(code1, code2)
    ast_sim = compute_ast_similarity(code1, code2)
    fcall_sim = compute_fcall_similarity(code1, code2)
    
    # Weighted average
    ensemble_score = (
        0.4 * jaccard_sim +   # Fast, accurate
        0.3 * ast_sim +       # Structure-aware
        0.3 * fcall_sim       # Semantic
    )
    
    return ensemble_score > 0.75

# Usage
is_clone = ensemble_detection(code1, code2)
```

## 📈 Performance Optimization Tips

1. **For Speed**: Use Jaccard or Function Calls methods (< 3ms)
2. **For Accuracy**: Use Output Analysis (94% accuracy)
3. **For Balance**: Use Winnow (88% F-measure, ~77ms)
4. **For Scale**: Use fingerprinting methods (Winnow, Rabin-Karp)
5. **For Precision**: Use Rolling Hash (93% precision)

### Scaling to Large Codebases

```python
# For millions of files, use:
# 1. Jaccard for initial filtering
# 2. AST or Output Analysis for verification

def scalable_clone_detection(files):
    # Step 1: Fast filtering with Jaccard
    candidates = []
    for f1, f2 in file_pairs(files):
        if compute_jaccard_similarity(f1, f2) > 0.70:
            candidates.append((f1, f2))
    
    # Step 2: Verify candidates with AST
    clones = []
    for f1, f2 in candidates:
        if compute_ast_similarity(f1, f2) > 0.75:
            clones.append((f1, f2))
    
    return clones
```


## 📚 Additional Resources

## 📝 Citation

If you use CodeSim in your research, please cite:

```bibtex
@InProceedings{martinez2024codesim,
    author    = {Martinez-Gil, Jorge},
    editor    = {Bludau, Peter and Ramler, Rudolf and Winkler, Dietmar and Bergsmann, Johannes},
    title     = {Source Code Clone Detection Using Unsupervised Similarity Measures},
    booktitle = {Software Quality as a Foundation for Security},
    year      = {2024},
    publisher = {Springer Nature Switzerland},
    address   = {Cham},
    pages     = {21--37},
    isbn      = {978-3-031-56281-5},
    doi       = {10.1007/978-3-031-56281-5_2}
}
```

## 📄 License

This project is licensed under the MIT License.


## 🙏 Acknowledgments

- **Dataset**: Oscar Karnalim for creating the IR-Plag dataset
- **Institution**: Software Competence Center Hagenberg (SCCH)
- **Conference**: SWQD 2024 organizers and reviewers
- **Community**: All contributors and users of this project
