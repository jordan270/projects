from project import get_driver_laps, get_fastest_lap, get_pit_stop


def test_get_driver_laps():
    fake_data = {
        "MRData": {
            "RaceTable": {
                "Races": [
                    {
                        "Laps": [
                            {
                                "number": "1",
                                "Timings": [
                                    {"driverId": "leclerc", "time": "1:30.0"},
                                    {"driverId": "verstappen", "time": "1:31.0"}
                                ]
                            }
                        ]
                    }
                ]
            }
        }
    }

    result = get_driver_laps(fake_data, "leclerc")
    assert result == [{"lap": "1", "time": "1:30.0"}]


def test_get_fastest_lap():
    fake_laps = [
        {"lap": "1", "time": "1:35.0"},
        {"lap": "2", "time": "1:32.0"},
        {"lap": "3", "time": "1:34.0"}
    ]

    result = get_fastest_lap(fake_laps)
    assert result == {"lap": "2", "time": "1:32.0"}


def test_get_pit_stop():
    fake_pit_data = {
        "MRData": {
            "RaceTable": {
                "Races": [
                    {
                        "PitStops": [
                            {
                                "driverId": "hamilton",
                                "lap": "5",
                                "stop": "1",
                                "time": "12:00",
                                "duration": "2.5"
                            }
                        ]
                    }
                ]
            }
        }
    }

    result = get_pit_stop(fake_pit_data)
    assert result == [{
        "driverId": "hamilton",
        "lap": "5",
        "stop": "1",
        "time": "12:00",
        "duration": "2.5"
    }]
