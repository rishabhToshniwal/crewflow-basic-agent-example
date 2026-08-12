from crewai.tools import tool
from pathlib import Path
import subprocess


OUTPUT_DIR = Path(__file__).parents[3] / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

### This is just a sample tool.
### You can add any custom tool here.

@tool("Write Poem File")
def write_poem_file(filename: str, content: str) -> str:
    """
    Write poem to a file in the output directory, replacing any existing
    file with the same name.
    Args:
        filename: The name of the file to write (e.g. "{topic}.txt").
        content: The text content to write.
    Returns:
        A confirmation message.
    """
    path = OUTPUT_DIR / filename
    path.write_text(content)
    return f"Wrote {len(content)} characters to {filename}."