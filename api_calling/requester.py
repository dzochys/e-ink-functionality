import os
from dotenv import load_dotenv
import requests
import json
from datetime import datetime


def get_departures(stop_name, num_departures):
    """Request and return data for a given stop and given number of departures as an array (individual connections) of dictionaries (the specifications)."""
    # Loads the variables from .env file into the environment
    load_dotenv()

    # Gets the desired variable from the environment
    api_key = os.getenv("GOLEMIO_API_KEY")

    url = "https://api.golemio.cz/v2/pid/departureboards"

    headers = {
        "accept": "application/json",
        "X-Access-Token": api_key,
    }

    # Filters out for desired parameters.
    parameters = {
        "names": stop_name,
        "limit": num_departures,
    }

    # Gets the data from the url with the given headers and parameters.
    response = requests.get(url, headers=headers, params=parameters, timeout=15)
    response.raise_for_status()

    # Converts the data to python friendly formatting
    data = response.json()

    # Assigns departures the array of departures
    departures = data.get("departures", [])

    # Prints the data in an easily readable format.
    # print(json.dumps(departures[2], indent=2, ensure_ascii=False)) # ensure_ascii=False preserves the czech characters in normal format

    # Creates an array for storing the departures one by one.
    dep_array_size = num_departures
    formatted_deps = [None] * dep_array_size

    # Prints the desired format for each of the requested departures.
    for index, dep in enumerate(departures):
        # Assigns the dictionary values while protecting against empty values.
        route_info = dep.get("route") or {}
        trip_info = dep.get("trip") or {}
        departure_info = dep.get("departure_timestamp") or {}
        delay_info = dep.get("delay") or {}

        line = str(route_info.get("short_name")) or ""
        destination = trip_info.get("headsign") or ""
        raw_dep_time = departure_info.get("predicted") or ""
        delay_value = str(delay_info.get("minutes")) or ""

        # Checks whether the predicted departure time is present. If not, it switches to scheduled departure.
        if raw_dep_time == "":
            raw_dep_time = departure_info.get("scheduled") or ""

            # Checks whether the scheduled departure time is present.
            if raw_dep_time == "":
                print("Error. There is no departure time given!")

                # Skips the current round of the loop if there is no departure time given.
                continue
            else:
                dt_dep_time = datetime.fromisoformat(raw_dep_time)
                final_dep_time = dt_dep_time.strftime("%H:%M")
                
                final_dep_data = {
                    "line_num": line,
                    "destination": destination,
                    "departure_time": str(final_dep_time),
                    "delay": delay_value
                }
        else:
            dt_dep_time = datetime.fromisoformat(raw_dep_time)
            final_dep_time = dt_dep_time.strftime("%H:%M")

            final_dep_data = {
                    "line_num": line,
                    "destination": destination,
                    "departure_time": str(final_dep_time),
                    "delay": delay_value
                }

        # Checks whether the delay value is present. If not, it inserts the delay value as None.
        if delay_value == "":
            final_dep_data = {
                    "line_num": line,
                    "destination": destination,
                    "departure_time": str(final_dep_time),
                    "delay": None
                }
        else:
            final_dep_data = {
                    "line_num": line,
                    "destination": destination,
                    "departure_time": str(final_dep_time),
                    "delay": delay_value
                }


        formatted_deps[index] = final_dep_data

    return formatted_deps


# print(get_departures("Vozovna Střešovice", 6))