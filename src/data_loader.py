import requests
import pandas as pd
 

BASE_URL = "http://ergast,com/api/f1"

def get_race_resilts(season: int) -> pd.DataFrame:

    """
    COLETA RESULTADOS DAS CORRIDAS DA TEMPORADA
    """
    url = f"{BASE_URL}/{season}/results.json?limit=500"
    response = requests.get(url)
    response.raise_for_status()


    data = response.json()
    races = data["MRData"]["RaceTable"]["Races"]


    rows = []

    for race in races:
        round_number = int(race["round"])
        race_name = race["raceName"]

        for result in race["Results"]:
            rows.append({
                "season": season,
                "round": round_number,
                "race_name": race_name,
                "driver_id": result["Driver"]["driverId"],
                "driver_name": f'{result["Driver"]["givenName"]} {result["Driver"]["familyName"]}',
                "constructor": result["Constructor"]["name"],
                "grid": int(result["grid"]),
                "position": int(result["position"]),
                "points": float(result["points"]),
                "status": result["status"]
            })
    return pd.DataFrame(rows)       