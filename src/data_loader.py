import requests
import pandas as pd
import sys
 

BASE_URL = "https://api.jolpi.ca/ergast/f1/"

def get_race_results(season: int) -> pd.DataFrame:

    """
    COLETA RESULTADOS DAS CORRIDAS DA TEMPORADA
    """

    offset = 0
    limit = 100
    all_rows = []
    while True:
        url = f"{BASE_URL}/{season}/results.json"
        params = {
            'limit': limit,
            'offset': offset }
        
        response = requests.get(url, params=params)
        response.raise_for_status()


        data = response.json()
        races = data["MRData"]["RaceTable"]["Races"]


        page_rows = []
        for race in races:
            round_number = int(race["round"])
            race_name = race["raceName"]

            for result in race["Results"]:
                page_rows.append({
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
        all_rows.extend(page_rows)
        #-- Quebra do Loop ---
        total_results = int(data["MRData"]["total"])

        # Se o numero de resultados coletados for igual ou maior que o total, sair do loop
        if len(all_rows) >= total_results:
            break
        # Senão
        offset += limit

        return pd.DataFrame(all_rows)      

