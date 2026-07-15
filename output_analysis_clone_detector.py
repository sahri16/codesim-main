import os
import re
import subprocess
from difflib import SequenceMatcher

from clone_detection_base import CloneDetectionExperiment


class OutputAnalysisCloneDetector(CloneDetectionExperiment):
    """Clone detector based on comparing the actual runtime output of two Java programs."""

    def _extract_class_name(self, java_code):
        match = re.search(r"class\s+(\w+)\s*{", java_code)
        if not match:
            return None
        return match.group(1)

    def _compile_and_run(self, java_code, program_input=""):
        class_name = self._extract_class_name(java_code)
        if class_name is None:
            return None  # Could not even find a class name; treat as non-runnable

        java_filename = f"{class_name}.java"
        class_filename = f"{class_name}.class"

        try:
            with open(java_filename, "w") as java_file:
                java_file.write(java_code)

            subprocess.run(["javac", java_filename], check=True, capture_output=True)

            process = subprocess.Popen(
                ["java", class_name],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            stdout, _stderr = process.communicate(input=program_input, timeout=10)
            return stdout.strip()

        except Exception:
            # Compilation error, runtime error, or timeout -> treat as non-comparable
            return None

        finally:
            for temp_file in (java_filename, class_filename):
                if os.path.exists(temp_file):
                    os.remove(temp_file)

    def compute_similarity(self, code_a, code_b):
        output_a = self._compile_and_run(code_a)
        output_b = self._compile_and_run(code_b)

        if output_a is None or output_b is None:
            return 0.0

        return SequenceMatcher(None, output_a, output_b).ratio()


if __name__ == "__main__":
    detector = OutputAnalysisCloneDetector(thresholds_to_try=[0.941])
    detector.report("Output Analysis")