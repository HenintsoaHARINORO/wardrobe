"""Open-Meteo weather adapter."""

import json
import urllib.parse
import urllib.request


def get_json(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read())


def get_weather(city, date, start_hour, hours):
    geo = get_json(
        "https://geocoding-api.open-meteo.com/v1/search?"
        + urllib.parse.urlencode({"name": city, "count": 1, "countryCode": "MU"})
    )
    if not geo.get("results"):
        raise ValueError(f"City not found: {city}")
    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]

    data = get_json(
        "https://api.open-meteo.com/v1/forecast?"
        + urllib.parse.urlencode({
            "latitude": lat, "longitude": lon,
            "hourly": "temperature_2m,apparent_temperature,precipitation_probability,relative_humidity_2m,wind_speed_10m,precipitation",
            "start_date": date, "end_date": date, "timezone": "auto",
        })
    )
    h = data["hourly"]
    idx = [i for i, t in enumerate(h["time"])
           if start_hour <= int(t[11:13]) < start_hour + hours]
    if not idx:
        raise ValueError("No forecast hours in that window")

    def vals(key):
        if key not in h:
            return []
        return [h[key][i] for i in idx if h[key][i] is not None]

    temp, feels = vals("temperature_2m"), vals("apparent_temperature")
    rain, hum, wind = vals("precipitation_probability"), vals("relative_humidity_2m"), vals("wind_speed_10m")
    return {
        "temp_c_range": [round(min(temp)), round(max(temp))],
        "feels_like_c_max": round(max(feels)),
        "rain_probability_pct_max": max(rain) if rain else None,
        "humidity_pct_avg": round(sum(hum) / len(hum)) if hum else None,
        "wind_kmh_max": round(max(wind)) if wind else None,
        "precipitation_mm_total": round(sum(vals("precipitation")), 1),
    }


class OpenMeteoWeatherProvider:
    def forecast(self, city, date, start_hour, hours):
        return get_weather(city, date, start_hour, hours)
