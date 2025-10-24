
from flask import Flask, jsonify, request

app = Flask(__name__)

numbers_db = {}
next_id = 1

def is_armstrong(n):
    order = len(str(n))
    total = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total += digit ** order
        temp //= 10
    return total == n

@app.route('/armstrong/<int:n>')
def armstrong(n):
    return jsonify({
        "Number": n,
        "Armstrong": is_armstrong(n),
        "Server IP": "122.234.213.53",
        "Other numbers": [1,23,43,5,3]
    })

@app.route('/numbers', methods=['GET'])
def get_numbers():
    return jsonify(list(numbers_db.values())), 200

@app.route('/numbers/<int:number_id>', methods=['GET'])
def get_number(number_id):
    number = numbers_db.get(number_id)
    if not number:
        return jsonify({"error": "Number not found"}), 404
    return jsonify(number), 200

@app.route('/numbers', methods=['POST'])
def create_number():
    global next_id
    data = request.get_json(force=True)
    n = data["number"]
    new_entry = {"id": next_id, "number": n, "armstrong": is_armstrong(n)}
    numbers_db[next_id] = new_entry
    next_id += 1
    return jsonify(new_entry), 201

@app.route('/numbers/<int:number_id>', methods=['PUT'])
def update_number(number_id):
    if number_id not in numbers_db:
        return jsonify({"error": "Number not found"}), 404
    data = request.get_json(force=True)
    n = data["number"]
    numbers_db[number_id].update({"number": n, "armstrong": is_armstrong(n)})
    return jsonify(numbers_db[number_id]), 200

@app.route('/numbers/<int:number_id>', methods=['DELETE'])
def delete_number(number_id):
    if number_id not in numbers_db:
        return jsonify({"error": "Number not found"}), 404
    deleted = numbers_db.pop(number_id)
    return jsonify({"message": "Number deleted", "number": deleted}), 200

if __name__ == "__main__":
    app.run(debug=True)

# from flask import Flask, jsonify

# app= Flask(__name__)

# @app.route('/armstrong/<int:n>')
# def armstrong(n):
#     sum =0
#     order = len(str(n))
#     copy_n = n
#     while(n>0):
#         digit = n%10
#         sum += digit **order
#         n = n//10
        
#     if(sum == copy_n):
#         print(f"{copy_n} is an armstrong number")
#         result = {
#             "Number": copy_n,
#             "Armstrong": True,
#             "Server IP": "122.234.213.53",
#             "Other numbers": [1, 23, 43, 5, 3]
#         }
#     else:
#         print(f"{copy_n} is not an ar,strong number")
#         result = {
#             "Number": copy_n,
#             "Armstrong": False,
#             "Server IP": "122.234.213.53",
#             "Other numbers": [1, 23, 43, 5, 3]
#         }
        
#     return jsonify(result)

# if __name__ == "__main__":
#     app.run(debug = True)
