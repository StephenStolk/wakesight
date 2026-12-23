import typer

app = typer.Typer(
    name="wakesight",
    help="Local-first audit and observability for AI coding agents.",
    no_args_is_help=True,
)

def version_callback(value: bool):
    if value:
        typer.echo("Wakesight v0.1.0")
        raise typer.Exit()

@app.callback()
def main(
    version: bool = typer.Option(
        None,
        "--version",
        "-v",
        help="Display the current Wakesight version.",
        callback=version_callback,
        is_eager=True,
    )
):
    """Wakesight CLI"""

@app.command()
def version():
    """Display the current Wakesight version."""
    typer.echo("Wakesight v0.1.0")


if __name__ == "__main__":
    app()

