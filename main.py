import click
import httpx

WTTR_BASE_URL = "https://wttr.in"

@click.command()
@click.argument('city')
def weather(city):
    """Fetch and display weather for given CITY using wttr.in API."""
    url = f"{WTTR_BASE_URL}/{city}?format=j1"
    try:
        response = httpx.get(url, timeout=5)
        response.raise_for_status()
    except httpx.RequestError:
        click.echo("Error: Failed to connect to the wttr.in service.")
        return
    except httpx.HTTPStatusError as exc:
        click.echo(f"HTTP error: {exc.response.status_code}")
        return

    try:
        data = response.json()
        current = data['current_condition'][0]
        temp_c = current['temp_C']
        condition = current['weatherDesc'][0]['value']
        humidity = current['humidity']
        click.echo(f"Weather for {city}")
        click.echo(f"Temperature: {temp_c}°C")
        click.echo(f"Condition: {condition}")
        click.echo(f"Humidity: {humidity}%")
    except (KeyError, IndexError, ValueError):
        click.echo("Error: Invalid response from wttr.in or city not found.")

if __name__ == '__main__':
    weather()
