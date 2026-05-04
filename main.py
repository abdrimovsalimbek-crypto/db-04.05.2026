from db import connection
conn = connection()
cur = conn.cursor()
conn.autocommit = True
# cur.execute(
#     "CREATE DATABASE Restaran"
# )   
# print("ok")
# cur.execute(
#     """CREATE TABLE new_orders(
#     id SERIAL,
#     menyu VARCHAR(100),
#     buyurtma_NAME VARCHAR(100),
#     name VARCHAR(100),
#     ) """
# )
# print("ok")
# cur.execute("""INSERT INTO new_orders(menyu, buyurtma_NAME, name) VALUES('shovirma', 'burger', 'lavash')""")
# print("ok") 
# cur.execute(
#    "SELECT COUNT(id),praducts FROM orders GROUP BY praducts"  
# )
# A=cur.fetchall()
# for b in A:
#     print(b)
 

