from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Static, RichLog, Input
from pathlib import Path

from rich.table import Table
from rich import box


class cmd(App):
    CSS_PATH = "style.tcss"

    def __init__(self) -> None:
        super().__init__()
        self.message = "Hello!"
        self.current_path = None
        self.files = []
        self.start_index = 0
        self.header_lines = 2
        self.name_padding = "    "

    def compose(self) -> ComposeResult:
        with Vertical(id="body"):
            with Horizontal():
                yield Static("", id="left")

                with Vertical(id="right"):
                    yield RichLog(id="log", markup=True)
                    yield Static("Bottom right", id="preview")

            yield Input(placeholder="> Type commands here...", id="input")

    def on_mount(self):
        self.current_path = Path(__file__).parent
        self.files = list(self.current_path.iterdir())

        left = self.query_one("#left", Static)

        table = Table(
            title=str(self.current_path),
            expand=True,
            box=box.SIMPLE_HEAVY,
            show_edge=False,
            pad_edge=True,
        )

        table.add_column("    Name", ratio=3)
        table.add_column("Type", ratio=1)
        table.add_column("Size", justify="right", ratio=1)

        for file in self.files:
            name = f"{self.name_padding}{file.name}"

            if file.is_dir():
                file_type = "Folder"
                size = "-"
            else:
                if file.suffix:
                    file_type = file.suffix
                else:
                    file_type = "File"

                size = self.format_size(file.stat().st_size)

            table.add_row(name, file_type, size)

        left.update(table)

        log = self.query_one("#log", RichLog)
        log.write("App started")
        log.write("[bold green]Ready[/]")

        #🚧testing format_size🚧
        log.write((self.format_size(2607)))

    def on_input_submitted(self, event: Input.Submitted):
        log = self.query_one("#log", RichLog)

        command = event.value
        log.write(f"> {command}")
        event.input.value = ""

    def format_size(self, size):
        units = ["B", "KB", "MB", "GB", "TB"]
        unit_index = 0

        while size >= 1024 and unit_index < len(units) - 1:
            size = size / 1024
            unit_index += 1

        return f"{size:.2f} {units[unit_index]}"


app = cmd()
app.run()