import re
from collections import Counter

from clone_detection_base import CloneDetectionExperiment


class JaccardCloneDetector(CloneDetectionExperiment):
    """Clone detector based on Jaccard similarity of code tokens."""

    def _clean_and_tokenize(self, source_code):
        """Removes comments/whitespace and returns a token frequency counter."""
        code_without_comments = re.sub(r"//.*?\n|/\*.*?\*/", "", source_code, flags=re.S)
        normalized_code = re.sub(r"\s+", " ", code_without_comments)
        word_tokens = re.findall(r"\b\w+\b", normalized_code)
        return Counter(word_tokens)

    def compute_similarity(self, code_a, code_b):
        tokens_a = self._clean_and_tokenize(code_a)
        tokens_b = self._clean_and_tokenize(code_b)

        shared_token_count = sum((tokens_a & tokens_b).values())
        total_token_count = sum((tokens_a | tokens_b).values())

        if total_token_count == 0:
            return 0.0

        return shared_token_count / total_token_count


if __name__ == "__main__":
    detector = JaccardCloneDetector(thresholds_to_try=[0.3, 0.454, 0.5])
    detector.report("Jaccard Similarity")