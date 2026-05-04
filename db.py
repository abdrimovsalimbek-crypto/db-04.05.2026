
import psycopg2
conncet = psycopg2.connect(
    host='localhost',
    database='library',
    user='postgres',
    password='salimboy'
)
conncet.autocommit = True