from nbformat import NotebookNode


class TestbookNode(NotebookNode):
    """
    Extends `NotebookNode` to perform assertions
    """

    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)

    @property
    def stdout(self) -> str:
        """Return stdout stream output"""
        return "".join(
            [
                output["text"]
                for output in self.get("outputs", [])
                if output.get("output_type") == "stream" and output.get("name") == "stdout"
            ]
        )

    @property
    def stderr(self) -> str:
        """Return stderr stream output"""
        return "".join(
            [
                output["text"]
                for output in self.get("outputs", [])
                if output.get("output_type") == "stream" and output.get("name") == "stderr"
            ]
        )

    @property
    def output_text(self) -> str:
        """Return all text output (stdout, stderr, and text/plain)"""
        text = ""
        for output in self.get("outputs", []):
            if "text" in output:
                text += output["text"]
            elif "data" in output and "text/plain" in output["data"]:
                text += output["data"]["text/plain"]

        return text.strip()

    @property
    def execute_result(self):
        """Return data from execute_result outputs"""
        return [
            output["data"]
            for output in self.get("outputs", [])
            if output.get("output_type") == "execute_result"
        ]

    def get_rich_output(self, mimetype: str):
        """Return output for a specific mimetype"""
        return [
            output["data"][mimetype]
            for output in self.get("outputs", [])
            if "data" in output and mimetype in output["data"]
        ]
