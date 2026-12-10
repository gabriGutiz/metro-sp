import asyncio
import sqlite3 as sqlite
import urllib.parse
from threading import Thread

import requests

from MetroSpApi.data.SqliteDatabase import Database
from MetroSpApi.domain.models import Stations

FILE_DB = "./data.db"


def get_lat_long(station_name):
    search = "Estação " + station_name + ", São Paulo"
    url = (
        "https://nominatim.openstreetmap.org/search?q="
        + urllib.parse.quote(search)
        + "&format=json"
    )

    print(f"GET {search}")
    response = requests.get(url)
    if response.ok:
        response_body = response.json()
        return (float(response_body[0]["lat"]), float(response_body[0]["lon"]))


def set_lat_long(con: sqlite.Connection, station: Stations):
    cur = con.cursor()
    (lat, long) = get_lat_long(station.name)

    print(f"Result {station.id}: {(lat, long)}")
    query = "UPDATE stations SET latitude=?, longitude=? WHERE id=?"
    cur.execute(query, (lat, long, station.id))
    con.commit()
    cur.close()


def main():
    db = Database(FILE_DB)
    stations = asyncio.run(db.get_stations())

    ts: list[Thread] = []
    for station in stations:
        t = Thread(
            target=set_lat_long,
            args=(
                db.connection,
                station,
            ),
        )
        t.start()
        ts.append(t)
    for t in ts:
        t.join()


if __name__ == "__main__":
    main()
