from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Static


class cmd(App):
    CSS_PATH = "style.tcss"

    def __init__(self) -> None:
        super().__init__()
        self.message="Hello!"

    def compose(self) -> ComposeResult:
        with Vertical(id="body"):
            with Horizontal():
                yield Static("Left panel", id="left")

                with Vertical(id="right"):
                   yield Static("Top right", id="top")
                   yield Static("Bottom right", id="bottom")
            yield Static("Down panel", id="down")


app = cmd()
app.run()