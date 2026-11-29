from cs50 import SQL

db = SQL("sqlite:///favorites.db")


#============================================================== 
# rows = db.execute("SELECT language, COUNT(*) AS n FROM FAVORITES GROUP BY language ORDER BY n DESC")

# for row in rows:
#     print(row["language"], row["n"])
#==============================================================

favorite = input("Favorite: ")

rows = db.execute(f"SELECT COUNT(*) AS n FROm favorites WHERE problem = ?", favorite)

row = rows[0]

print(row["n"])