# F1 Race Analyzer
#### Video Demo: <https://youtu.be/RS_5UQNDuHs>
#### Description:

## What is F1 Race Analyzer?
F1 Race Analyzer is a Python command-line program that fetches live
Formula 1 race data from the Jolpica API. The program allows users to
analyze any F1 race from any season by entering a year, round number,
and driver ID. It then provides lap times, fastest lap, and pit stop
data for that race.

## Why I Built This
I chose this project because I am a Formula 1 fan and wanted to build
something I would actually use. Most CS50P final projects are to-do apps
or calculators — I wanted to build something unique that works with real
live data.

## Project Files

### project.py
This is the main file of the project. It contains the main() function
and all core functions:

- **main()**: Handles user input and the menu loop. It asks the user
for a year, round number, and driver ID, then presents a menu with
four options. It keeps looping until the user exits.

- **get_f1_data(year, round, endpoint)**: Fetches data from the
Jolpica API using the requests library. It builds the URL dynamically
using an f-string and returns the parsed JSON. It handles errors like
connection failures and timeouts gracefully by returning an empty
dictionary.

- **get_driver_laps(data, driver_id)**: Takes the full race lap data
and a driver ID and returns only the laps for that specific driver.
It uses a nested loop to go through each lap and each timing entry
to find matching driver data.

- **get_fastest_lap(laps)**: Takes a list of laps and returns the
lap with the smallest time using Python's built-in min() function
with a lambda key.

- **get_pit_stop(data)**: Parses the pit stop data from the API and
returns a list of all pit stops in the race with driver ID, lap
number, stop number, time, and duration.

### test_project.py
Contains three test functions using pytest — one for each core
function. Each test uses fake sample data instead of calling the
real API, making the tests fast and reliable.

### requirements.txt
Lists the only external library needed — requests. All other modules
used (sys) are part of Python's standard library.

## Design Choices

### Why Jolpica API?
I originally planned to use FastF1 but it had compatibility issues
with Python 3.13. I switched to the Jolpica API which is a free,
reliable REST API with no authentication needed and works with plain
requests.

### Why Separate Functions?
Each function has one job — fetching, parsing laps, finding fastest
lap, parsing pit stops. This makes the code easier to test and
maintain. It also meets CS50P's requirement of having three or more
testable functions outside main().

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Run the program:
   python project.py

3. Enter when prompted:
   - Year: e.g. 2023
   - Round: e.g. 1 (Bahrain), 6 (Monaco)
   - Driver ID: e.g. max_verstappen, lewis_hamilton, charles_leclerc

## Libraries Used
- requests — for making HTTP calls to the Jolpica API

## Author
Garv Kapoor
GitHub: https://github.com/jordan270
