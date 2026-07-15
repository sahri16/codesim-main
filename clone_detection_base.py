import os


class CloneDetectionExperiment:
    """
    Base class that runs a clone-detection experiment over the
    IR-Plag-Dataset folder using a similarity function supplied by a subclass.

    Subclasses only need to implement `compute_similarity(code_a, code_b)`.
    """

    def __init__(self, dataset_folder_name="IR-Plag-Dataset", thresholds_to_try=None):
        self.dataset_path = os.path.join(os.getcwd(), dataset_folder_name)
        self.thresholds_to_try = thresholds_to_try or [0.5]

        # Best result tracking
        self.best_threshold = 0
        self.best_accuracy = 0
        self.final_precision = 0
        self.final_recall = 0
        self.final_f_measure = 0

    def compute_similarity(self, code_a, code_b):
        """Must be implemented by each specific detector (Jaccard, AST, etc.)."""
        raise NotImplementedError("Subclasses must implement compute_similarity()")

    def _read_file(self, path):
        with open(path, "r") as f:
            return f.read()

    def _find_single_java_file(self, folder_path):
        java_files = [f for f in os.listdir(folder_path) if f.endswith(".java")]
        if len(java_files) == 1:
            return java_files[0]
        return None

    def _iterate_case_folders(self):
        """
        Yields (original_code, comparison_code, is_actually_plagiarized)
        for every case in the dataset.
        """
        for case_name in os.listdir(self.dataset_path):
            case_path = os.path.join(self.dataset_path, case_name)
            if not os.path.isdir(case_path):
                continue

            original_folder = os.path.join(case_path, "original")
            original_filename = self._find_single_java_file(original_folder)

            if original_filename is None:
                print(f"Warning: could not find exactly one Java file in {original_folder}")
                continue

            original_code = self._read_file(os.path.join(original_folder, original_filename))

            for label_folder, is_plagiarized in [("plagiarized", True), ("non-plagiarized", False)]:
                label_path = os.path.join(case_path, label_folder)
                if not os.path.isdir(label_path):
                    continue

                for root, _dirs, files in os.walk(label_path):
                    for filename in files:
                        if filename.endswith(".java"):
                            comparison_code = self._read_file(os.path.join(root, filename))
                            yield original_code, comparison_code, is_plagiarized

    def run(self):
        """
        Runs the experiment across all configured thresholds and stores
        the best-performing threshold along with its metrics.
        """
        for threshold in self.thresholds_to_try:
            true_positives = 0
            false_positives = 0
            false_negatives = 0
            correct_predictions = 0
            total_cases = 0

            for original_code, comparison_code, is_plagiarized in self._iterate_case_folders():
                similarity_score = self.compute_similarity(original_code, comparison_code)

                total_cases += 1

                # Note: matches original threshold logic exactly, including the
                # >= / <= boundary convention used for plagiarized vs non-plagiarized cases.
                if is_plagiarized:
                    if similarity_score >= threshold:
                        true_positives += 1
                        correct_predictions += 1
                    else:
                        false_negatives += 1
                else:
                    if similarity_score <= threshold:
                        correct_predictions += 1
                    else:
                        false_positives += 1

            if total_cases == 0:
                continue

            accuracy = correct_predictions / total_cases
            precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
            recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
            f_measure = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0

            if accuracy > self.best_accuracy:
                self.best_accuracy = accuracy
                self.best_threshold = threshold
                self.final_precision = precision
                self.final_recall = recall
                self.final_f_measure = f_measure

        return {
            "threshold": self.best_threshold,
            "accuracy": self.best_accuracy,
            "precision": self.final_precision,
            "recall": self.final_recall,
            "f_measure": self.final_f_measure,
        }

    def report(self, method_name):
        result = self.run()
        print(
            f"{method_name} -> Best threshold: {result['threshold']}, "
            f"Accuracy: {result['accuracy']:.2f}, "
            f"Precision: {result['precision']:.2f}, "
            f"Recall: {result['recall']:.2f}, "
            f"F-measure: {result['f_measure']:.2f}"
        )
        return result