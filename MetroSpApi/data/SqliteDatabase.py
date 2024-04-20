
import sqlite3 as sqlite
from typing import List, Tuple

from MetroSpApi.domain.models import Lines, Stations


DATABASE_PATH: str = './data.db'


def query_execution(func: callable):
    def wrapper(*xs, **kws):
        try:
            result = func(*xs, **kws)

            return result
        except Exception as ex:
            print(f'Query error: {ex}')
    return wrapper


class Database:
    connection = None

    def __init__(self, db_path=DATABASE_PATH):
        if Database.connection is None:
            try:
                Database.connection = sqlite.connect(db_path, check_same_thread=False)
            except Exception as error:
                print("Error: Connection not established {}".format(error))


    def get_connection() -> sqlite.Connection:
        return Database.connection


    async def _execute_query(query: str, convert_type: type, params: Tuple = ()):
        cursor = Database.connection.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            cursor.row_factory = lambda cursor, row: convert_type(*row)
            results: list[convert_type] = cursor.fetchall()
            return results
        except Exception as ex:
            print(f'Error executing query: {ex}')
            return list()
        finally:
            cursor.close()


    @query_execution
    async def get_lines(self) -> List[Lines]:
        query = '''SELECT * FROM lines;'''
        return await Database._execute_query(query, Lines)


    @query_execution
    async def get_stations(self) -> List[Stations]:
        query = '''SELECT id, name FROM stations;'''
        return await Database._execute_query(query, Stations)


    @query_execution
    async def get_lines_from_station(self, station_id: int) -> List[Lines]:
        query = '''
            SELECT
                l.id, l.name, l.number
            FROM stations s
            LEFT JOIN stations_lines sl
                ON s.id = sl.station_id
            LEFT JOIN lines l
                ON sl.line_number = l.number
            WHERE s.id = ?;
        '''
        return await Database._execute_query(query, Lines, (station_id,))


    @query_execution
    async def get_station_by_id(self, station_id: int) -> Stations:
        query = '''SELECT id, name, latitude, longitude FROM stations WHERE id=?;'''
        stations = await Database._execute_query(query, Stations, (station_id,))

        if stations:
            return stations[0]
        return None


    @query_execution
    async def get_station_connections(self, station_id: int) -> List[int]:
        query = '''
            SELECT station_id_to
            FROM stations s
            LEFT JOIN stations_connections sc
                ON s.id = sc.station_id_from
            WHERE s.id=?;'''
        return await Database._execute_query(query, str, (station_id,))
