from db_connect import add_db
db = add_db()
products = db["Products"].find({})
for p in products :
    print(p)