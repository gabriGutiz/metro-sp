
import sqlite3 as sqlite
from typing import List, Tuple

from MetroSpApi.domain.models import Lines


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

    def __init__(self):
        if Database.connection is None:
            try:
                Database.connection = sqlite.connect(DATABASE_PATH, check_same_thread=False)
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


