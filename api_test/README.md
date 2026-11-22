# api_test

A small Python script that calls the free [Open-Meteo](https://open-meteo.com/) weather API and prints the current weather for Bengaluru.

- No API key or signup needed.
- Uses only the Python standard library (`urllib`), so there's nothing to install.

## Run

```bash
python3 api_test/api_test.py
```

Example output:

```
Location : Bengaluru (12.970123, 77.56364)
Time     : 2026-11-22T10:45 (GMT)
Temp     : 28.6 °C
Humidity : 31 %
Wind     : 9.4 km/h
```

## Change the location

Edit `CITY`, `LATITUDE` and `LONGITUDE` at the top of `api_test.py`.
