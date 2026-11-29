def daily_to_records(daily: dict, region: str) -> list[dict]:
    records = []
    number_of_days = len(daily["time"])

    for position in range(number_of_days):
        record = {
            "region": region,
            "date": daily["time"][position],
            "sunshine_duration": daily["sunshine_duration"][position],
            "rain_sum": daily["rain_sum"][position],
            "wind_speed_10m_max": daily["wind_speed_10m_max"][position],
            "temperature_2m_mean": daily["temperature_2m_mean"][position],
        }
        records.append(record)

    return records


if __name__ == "__main__":
    daily = {
        "time": ["2026-06-01", "2026-06-02", "2026-06-03"],
        "sunshine_duration": [35781.45, 54674.26, 9326.59],
        "rain_sum": [12.30, 0.10, 5.50],
        "wind_speed_10m_max": [13.9, 11.6, 14.3],
        "temperature_2m_mean": [22.1, 19.5, 18.4],
    }

    print(daily_to_records(daily, "North"))
