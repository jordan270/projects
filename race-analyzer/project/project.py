import requests
import sys


from requests.exceptions import ConnectionError, Timeout, HTTPError

def main():
    year = input("Year: ")
    round = input("Round: ")
    driver_id = input("driver: ")
    print("[1] Show all laps for a driver\n"
          "[2] Show fastest lap for a driver\n"
          "[3] Show pit stops \n"
          "[4] exit \n")


    while True:
        choice = int(input("Choose: "))
        if choice == 1:
            data = get_f1_data(year, round, "laps")
            print(get_driver_laps(data, driver_id))

        elif choice == 2:
            data = get_f1_data(year, round, "laps")
            laps = get_driver_laps(data, driver_id)
            print(get_fastest_lap(laps))

        elif choice == 3:
            data = get_f1_data(year, round, "pitstops")
            print(get_pit_stop(data))

        elif choice == 4:
            sys.exit("Goodbye")
        else:
            print("invalid choice!")



def get_f1_data(year, round, endpoint):
    try:
        response = requests.get(f"https://api.jolpi.ca/ergast/f1/{year}/{round}/{endpoint}/")
        return response.json()
    except (ConnectionError, Timeout, HTTPError) as e:
        print(f"API error: {e}")
    return {}

def get_driver_laps(data, driver_id):
    results = []
    for lap in data["MRData"]["RaceTable"]["Races"][0]["Laps"]:
        for timing in lap["Timings"]:
            if timing["driverId"] == driver_id:
                results.append({"lap": lap["number"], "time": timing["time"]})

    return results

def get_fastest_lap(laps):
    return min(laps, key=lambda lap: lap["time"])


def get_pit_stop(data):
    stop = []
    for pit in data["MRData"]["RaceTable"]["Races"][0]["PitStops"]:
        stop.append( {
                            "driverId": pit["driverId"],
                            "lap": pit["lap"],
                            "stop": pit["stop"],
                            "time": pit["time"],
                            "duration": pit["duration"],
                        },)
    return stop

if __name__ == "__main__":
    main()






