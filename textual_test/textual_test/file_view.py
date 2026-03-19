from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Static, RichLog, Input
from pathlib import Path


class cmd(App):
    CSS_PATH = "style.tcss"

    def __init__(self) -> None:
        super().__init__()
        self.message="Hello!"

    def compose(self) -> ComposeResult:
        with Vertical(id="body"):
            with Horizontal():
                yield Static("", id="left")

                with Vertical(id="right"):
                   yield RichLog(id="log", markup=True)
                   yield Static("Bottom right", id="preview")
            yield Input(placeholder="> Type commands here...", id="input")
    
    def on_mount(self):
        self.current_path=Path(__file__).parent
        files = list(self.current_path.iterdir())

        left = self.query_one("#left", Static)
        lines = []
        for file in files:
            if file.is_dir():
                lines.append(f"[DIR] {file.name}")
            else:
                lines.append(f"      {file.name}")

        left.update("\n".join(lines))

        log = self.query_one("#log", RichLog)
        log.write("App started")
        log.write("[bold green]Ready[/]")

    def on_input_submitted(self, event: Input.Submitted):
        log = self.query_one("#log", RichLog)

        command = event.value
        log.write(f"> {command}")
        event.input.value=""

#🚧just testing --- deleting later🚧
#print(Path(__file__))
#current_path = Path(__file__).parent
#for x in list(current_path.iterdir()):
#    print(x)

app = cmd()
app.run()
