import re
from crewai.tools import BaseTool


class StackTraceParserTool(BaseTool):
    name: str = "StackTraceParser"
    description: str = (
        "Extracts exception type, file name, "
        "line number, and method from stack traces."
    )

    def _run(self, trace: str) -> str:

        result = {
            "exception_type": None,
            "file": None,
            "line": None,
            "method": None
        }

        lines = trace.strip().split("\n")

        # Extract exception
        if lines:
            exception_match = re.search(
                r"([A-Za-z0-9_]+Exception)",
                lines[0]
            )

            if exception_match:
                result["exception_type"] = exception_match.group(1)

        # Extract first stack frame
        for line in lines:
            frame_match = re.search(
                r"at .*\\.(\\w+)\\(([^:]+):(\\d+)\\)",
                line
            )

            if frame_match:
                result["method"] = frame_match.group(1)
                result["file"] = frame_match.group(2)
                result["line"] = int(frame_match.group(3))
                break

        return str(result)