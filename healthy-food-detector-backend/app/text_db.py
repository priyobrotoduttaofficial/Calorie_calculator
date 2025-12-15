import pymysql

try:
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="suvo2002",
        database="healthy_food_db"
    )
    print("✅ Connection successful!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)
