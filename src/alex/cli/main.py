import click

@click.group()
def cli():
    print("Welcome to the Alex CLI!")

@cli.command()
@click.option("--data", required=True)
@click.option("--epochs", default=10)
def train(data, epochs):
    click.echo(f"Train with data={data}, epochs={epochs}")

if __name__ == "__main__":
    cli()