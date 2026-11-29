import ast
from .codeartifact import CodeArtifact


class ScriptArtifact(CodeArtifact):
    OPERATIONS = {
        "dropna", "fillna", "drop_duplicates", "replace",
        "drop", "rename", "astype", "duplicated",
        "isna", "notna", "sort_values", "reset_index",
    }

    def parse_operations(self):
        code = self.read_raw_content()
        tree = ast.parse(code, filename=str(self.filepath))
        found = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                name = node.func.attr
                if name in self.OPERATIONS and name not in found:
                    found.append(name)

        return found
