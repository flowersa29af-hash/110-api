from flask import Flask, jsonify

app = Flask(__name__) # Create a Flask application instance


#Endpoint for saying hi to cohort 72
# GET to http://localhost:5000/say-hi
@app.get('/say-hi')
def function_say_hi():
    return jsonify("Hello cohort 72")


#Endpoint for saying hi to cohort 73
# GET to http://localhost:5000/say-hi-73
@app.get('/say-hi-73')
def function_say_hi_73():
    return jsonify("Hello cohort 73")

students_cohort_72 = ["Ryan", "Aaron", "Shanee", "Kydani", "Jordan", "John", "Thai"]

# GET http://127.0.0.1:5000/students-cohort-72
@app.get('/students-cohort-72')
def function_get_students_cohort_72():
    return jsonify(students_cohort_72)


#----------Coupons-----------
coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "SPOOKY25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}
]

# GET http://127.0.0.1:5000/api/coupons
@app.get("/api/coupons")
def function_get_coupons():
    return jsonify(coupons)


# GET http://127.0.0.1:5000/api/coupons/count
@app.get("/api/coupons/count")
def function_get_coupons_count():
    return jsonify(len(coupons))

def add_one(num):
    return num + 1
print(add_one(5))   










app.run(debug=True) # Run the Flask application in debug mode, enabling hot reloading
