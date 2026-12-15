import typer
import httpx

cli = typer.Typer(help="Check live asset prices from your terminal.")

@cli.command()
def price(coin_id: str = typer.Argument("bitcoin", help="CoinGecko asset ID (e.g., bitcoin, ethereum)")):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id.lower()}&vs_currencies=usd"
    resp = httpx.get(url, timeout=10.0)
    data = resp.json()
    if coin_id.lower() not in data:
        typer.echo(f"Asset '{coin_id}' not found.")
        raise typer.Exit(code=1)
    typer.echo(f"{coin_id.upper()}: ${data[coin_id.lower()]['usd']:,.2f} USD")

if __name__ == "__main__":
    cli()
