import javalang
from difflib import SequenceMatcher

from clone_detection_base import CloneDetectionExperiment


class AstCloneDetector(CloneDetectionExperiment):
    """Clone detector based on comparing the structure of parsed ASTs."""

    def _parse_to_ast(self, source_code):
        tokens = javalang.tokenizer.tokenize(source_code)
        parser = javalang.parser.Parser(tokens)
        return parser.parse()

    def _ast_to_flat_string(self, ast_tree):
        return str(ast_tree).replace("\n", "")

    def compute_similarity(self, code_a, code_b):
        try:
            ast_a = self._parse_to_ast(code_a)
            ast_b = self._parse_to_ast(code_b)
        except (javalang.parser.JavaSyntaxError, javalang.tokenizer.LexerError):
            # If a file fails to parse, treat it as having no structural similarity
            return 0.0

        string_a = self._ast_to_flat_string(ast_a)
        string_b = self._ast_to_flat_string(ast_b)

        return SequenceMatcher(None, string_a, string_b).ratio()


if __name__ == "__main__":
    detector = AstCloneDetector(thresholds_to_try=[0.1, 0.5, 0.52])
    detector.report("AST Similarity")