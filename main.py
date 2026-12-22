import sqlite3
from flask import Flask, jsonify, request, render_template, redirect, url_for, g

app = Flask(__name__)  # Create a Flask application instance

DATABASE = "coupons.db"  # SQLite file created next to main.py


# ---------- Database helpers ----------

def get_db():
    """Open one database connection per request and reuse it."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row  # rows behave like dicts
    return g.db


@app.teardown_appcontext
def close_db(exception):
    """Close the connection when the request ends."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the coupons table and add starter data if it is empty."""
    db = sqlite3.connect(DATABASE)
    db.execute("""
        CREATE TABLE IF NOT EXISTS coupons (
            _id      INTEGER PRIMARY KEY AUTOINCREMENT,
            code     TEXT    NOT NULL UNIQUE,
            discount INTEGER NOT NULL
        )
    """)
    count = db.execute("SELECT COUNT(*) FROM coupons").fetchone()[0]
    if count == 0:
        db.executemany(
            "INSERT INTO coupons (code, discount) VALUES (?, ?)",
            [("WELCOME10", 10), ("SPOOKY25", 25), ("VIP50", 50)],
        )
    db.commit()
    db.close()


def validate_coupon(data):
    """Return an error message if the coupon data is bad, otherwise None."""
    if not data:
        return "Request body must be JSON"
    code = data.get("code")
    discount = data.get("discount")
    if not isinstance(code, str) or not code.strip():
        return "'code' is required and must be text"
    if not isinstance(discount, int) or not (1 <= discount <= 100):
        return "'discount' is required and must be a whole number from 1 to 100"
    return None


# ---------- Simple endpoints (from class) ----------

# GET http://127.0.0.1:5000/say-hi
@app.get("/say-hi")
def function_say_hi():
    return jsonify("Hello cohort 72")


# GET http://127.0.0.1:5000/say-hi-73
@app.get("/say-hi-73")
def function_say_hi_73():
    return jsonify("Hello cohort 73")


students_cohort_72 = ["Ryan", "Aaron", "Shanee", "Kydani", "Jordan", "John", "Thai"]

# GET http://127.0.0.1:5000/students-cohort-72
@app.get("/students-cohort-72")
def function_get_students_cohort_72():
    return jsonify(students_cohort_72)


#----------------------- Path Parameters----------------------------------
# GET http://127.0.0.1:5000/greet/<mike>

@app.get("/greet/<string:student_name>")
def say_hi_to_student(student_name):
    return jsonify(f"Hello {student_name}")

# Get http://127.0.0.1:5000/cohort/<72>
@app.get("/cohort/<int:cohort_number>")
def get_cohort_number(cohort_number):
    return jsonify({"cohort_num": cohort_number})


# ---------- Products Data ----------


products = [
        {
            "_id": 1,
            "name": "Nintendo Switch",
            "price": 499.99
         },
        {
            "_id": 2,
            "name": "PlayStation 5",
            "price": "549.99"
        },
        {
            "_id": 3,
            "name": "Xbox Series X",
            "price": 650.99
        }

    ]


# GET http://127.0.0.1:5000/api/products

@app.get("/api/products")
def function_get_products():
    return jsonify(products)   


#---------------GET http://127.0.0.1:5000/api/products/<int:product_id>
@app.get("/api/products/<int:product_id>")
def get_product_by_id(product_id):
    # logic Here
    for product in products:
        print(product ["_id"])
        if product["_id"] == product_id:
            return jsonify({
                "data": product
            })

    return jsonify({"error": "Product not found"}), 404



# POST http://127.0.0.1:5000/api/products   body: {"name": "Nintendo Switch", "price": 499.99}
@app.post("/api/products")
def create_product():
    new_product = request.get_json()
    print(new_product)
    new_product["_id"] = products[-1]["_id"]+1 #creating _id key and its value
    products.append(new_product)
    return jsonify({
        "message": "product created successfully"
    }), 201 # 201 Created




coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "SPOOKY25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}
]

# Assignment: 3 Restful Endpoints for Coupons

# @app.post("/api/coupons")
# def create_coupon():
#     new_coupon = request.get_json()
#     print(new_coupon)
#     new_coupon["_id"] = coupons[-1]["_id"]+1 #creating _id key and its value
#     coupons.append(new_coupon)
#     return jsonify({
#         "message": "coupon created successfully"
#     }), 201 # 201 Created


# # GET http://127.0.0.1:5000/api/coupons/<int:coupon_id>
# @app.get("/api/coupons/<int:coupon_id>")
# def get_coupon_by_id(coupon_id):
#     for coupon in coupons:
#         print(coupon["_id"])
#         if coupon["_id"] == coupon_id:
#             return jsonify({
#                 "data": coupon
#             })
#
#     return jsonify({"error": "Coupon not found"}), 404



# PUT  http://127.0.0.1:5000/api/products/2
@app.put("/api/products/<int:product_id>")
def update_product_by_id(product_id):
    # logic to update a product by ID
    updated_product = request.get_json() #
    for product in products:
        if product["_id"] == product_id:
            # update the product
            product["name"] = updated_product["name"]
            product["price"] = updated_product["price"]
            return jsonify({"message": "product updated successfully"}), 200

    return jsonify({"message": "product not found"}), 404





# Delete http://127.0.0.1:5000/api/products/<2>

@app.delete("/api/products/<int:product_id>")
def delete_product_by_id(product_id):
    for product in products:
        if product["_id"] == product_id:
            products.remove(product)
            return jsonify({
                "message": "product deleted successfully"
            }), 200

    return jsonify({"error": "Product not found"}), 404


#--------------------------Final Report-----------------------------------


# GET http://127.0.0.1:5000/api/coupons
@app.get("/api/coupons")
def get_coupons():
    return jsonify(coupons), 200  # 200 OK


# GET http://127.0.0.1:5000/api/coupons/count
@app.get("/api/coupons/count")
def get_coupons_count():
    count = len(coupons)  # how many coupons are in the list
    return jsonify({"count": count}), 200  # 200 OK



@app.post("/api/coupons")
def create_coupon_final():
    new_coupon = request.get_json()
    print(new_coupon)
    # validate: code and discount are required
    if not new_coupon or "code" not in new_coupon or "discount" not in new_coupon:
        return jsonify({"error": "code and discount are required"}), 400  # 400 Bad Request
    new_coupon["_id"] = coupons[-1]["_id"]+1 #creating _id key and its value
    coupons.append(new_coupon)
    return jsonify({
        "message": "coupon created successfully"
    }), 201 # 201 Created



# GET http://127.0.0.1:5000/api/coupons/<int:coupon_id>
@app.get("/api/coupons/<int:coupon_id>")
def get_coupon_by_id_final(coupon_id):
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            return jsonify({
                "data": coupon
            }), 200  # 200 OK

    return jsonify({"error": "Coupon not found"}), 404  # 404 Not Found


# PUT http://127.0.0.1:5000/api/coupons/<int:coupon_id>   body: {"code": "WELCOME15", "discount": 15}
@app.put("/api/coupons/<int:coupon_id>")
def update_coupon_by_id(coupon_id):
    updated_coupon = request.get_json()
    # validate: code and discount are required
    if not updated_coupon or "code" not in updated_coupon or "discount" not in updated_coupon:
        return jsonify({"error": "code and discount are required"}), 400  # 400 Bad Request
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            # update the coupon
            coupon["code"] = updated_coupon["code"]
            coupon["discount"] = updated_coupon["discount"]
            return jsonify({"message": "coupon updated successfully"}), 200  # 200 OK

    return jsonify({"error": "Coupon not found"}), 404  # 404 Not Found


# DELETE http://127.0.0.1:5000/api/coupons/<int:coupon_id>
@app.delete("/api/coupons/<int:coupon_id>")
def delete_coupon_by_id(coupon_id):
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupons.remove(coupon)
            return jsonify({"message": "coupon deleted successfully"}), 200  # 200 OK

    return jsonify({"error": "Coupon not found"}), 404  # 404 Not Found







            





























"""
# ---------- RESTful API: Coupons (stored in SQLite) ----------

# GET http://127.0.0.1:5000/api/coupons
@app.get("/api/coupons")
def function_get_coupons():
    rows = get_db().execute("SELECT * FROM coupons ORDER BY _id").fetchall()
    return jsonify([dict(row) for row in rows])


# GET http://127.0.0.1:5000/api/coupons/count
@app.get("/api/coupons/count")
def function_get_coupons_count():
    count = get_db().execute("SELECT COUNT(*) FROM coupons").fetchone()[0]
    return jsonify(count)


# GET http://127.0.0.1:5000/api/coupons/1
@app.get("/api/coupons/<int:coupon_id>")
def function_get_coupon(coupon_id):
    row = get_db().execute("SELECT * FROM coupons WHERE _id = ?", (coupon_id,)).fetchone()
    if row is None:
        return jsonify({"error": "Coupon not found"}), 404
    return jsonify(dict(row))


# POST http://127.0.0.1:5000/api/coupons   body: {"code": "SAVE20", "discount": 20}
@app.post("/api/coupons")
def function_create_coupon():
    data = request.get_json(silent=True)
    error = validate_coupon(data)
    if error:
        return jsonify({"error": error}), 400

    db = get_db()
    try:
        cursor = db.execute(
            "INSERT INTO coupons (code, discount) VALUES (?, ?)",
            (data["code"].strip().upper(), data["discount"]),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "A coupon with that code already exists"}), 409

    new_row = db.execute("SELECT * FROM coupons WHERE _id = ?", (cursor.lastrowid,)).fetchone()
    return jsonify(dict(new_row)), 201


# PUT http://127.0.0.1:5000/api/coupons/1   body: {"code": "WELCOME15", "discount": 15}
@app.put("/api/coupons/<int:coupon_id>")
def function_update_coupon(coupon_id):
    data = request.get_json(silent=True)
    error = validate_coupon(data)
    if error:
        return jsonify({"error": error}), 400

    db = get_db()
    try:
        cursor = db.execute(
            "UPDATE coupons SET code = ?, discount = ? WHERE _id = ?",
            (data["code"].strip().upper(), data["discount"], coupon_id),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "A coupon with that code already exists"}), 409

    if cursor.rowcount == 0:
        return jsonify({"error": "Coupon not found"}), 404
    row = db.execute("SELECT * FROM coupons WHERE _id = ?", (coupon_id,)).fetchone()
    return jsonify(dict(row))


# DELETE http://127.0.0.1:5000/api/coupons/1
@app.delete("/api/coupons/<int:coupon_id>")
def function_delete_coupon(coupon_id):
    db = get_db()
    cursor = db.execute("DELETE FROM coupons WHERE _id = ?", (coupon_id,))
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({"error": "Coupon not found"}), 404
    return jsonify({"message": f"Coupon {coupon_id} deleted"})


# ---------- Template rendering (HTML pages) ----------

# GET http://127.0.0.1:5000/
@app.get("/")
def home_page():
    return render_template("index.html", students=students_cohort_72)


# GET http://127.0.0.1:5000/coupons
@app.get("/coupons")
def coupons_page():
    rows = get_db().execute("SELECT * FROM coupons ORDER BY _id").fetchall()
    return render_template("coupons.html", coupons=rows, error=request.args.get("error"))


# POST from the form on the /coupons page
@app.post("/coupons")
def coupons_page_add():
    code = request.form.get("code", "")
    discount = request.form.get("discount", "")
    data = {"code": code, "discount": int(discount) if discount.isdigit() else None}

    error = validate_coupon(data)
    if not error:
        db = get_db()
        try:
            db.execute(
                "INSERT INTO coupons (code, discount) VALUES (?, ?)",
                (code.strip().upper(), data["discount"]),
            )
            db.commit()
        except sqlite3.IntegrityError:
            error = "A coupon with that code already exists"

    if error:
        return redirect(url_for("coupons_page", error=error))
    return redirect(url_for("coupons_page"))


# POST from the delete button on the /coupons page
@app.post("/coupons/<int:coupon_id>/delete")
def coupons_page_delete(coupon_id):
    db = get_db()
    db.execute("DELETE FROM coupons WHERE _id = ?", (coupon_id,))
    db.commit()
    return redirect(url_for("coupons_page"))

"""
if __name__ == "__main__":
    init_db()
    app.run(debug=True)  # Run in debug mode, enabling hot reloading
