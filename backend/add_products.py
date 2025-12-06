from db_connect import add_db
db = add_db()
collection = db["Products"]

new_product = {
    "name": "Smart Phone",
    "price": 20000,
    "Brand": "Apple",
    "stock": 40
}
result = collection.insert_one(new_product)
print("Product successfully inserted! Id:", result.inserted_id)