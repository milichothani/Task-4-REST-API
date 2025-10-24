Flask Armstrong Number & CRUD API

A simple REST API built with Flask that allows you to:

Check if a number is an Armstrong number

Perform CRUD operations on numbers stored in memory

Features

GET /armstrong/<number> – Check if a number is Armstrong

POST /numbers – Add a new number

GET /numbers – Get all numbers

GET /numbers/<id> – Get a single number by ID

PUT /numbers/<id> – Update a number

DELETE /numbers/<id> – Delete a number

All responses are returned in JSON format.

Requirements

Python 3.x

Flask

Install Flask:

pip install flask

Running the App

Open terminal or PowerShell

Navigate to the project folder

Run the Flask app:

python app.py


Flask server will start at:

http://127.0.0.1:5000

API Usage
1️⃣ Check Armstrong number
GET /armstrong/<number>


Example (PowerShell):

Invoke-RestMethod -Uri http://127.0.0.1:5000/armstrong/153 -Method GET


Response:

{
  "Number": 153,
  "Armstrong": true,
  "Server IP": "122.234.213.53",
  "Other numbers": [1,23,43,5,3]
}

2️⃣ Create a number (POST)
Invoke-RestMethod -Uri http://127.0.0.1:5000/numbers -Method POST -Body '{"number":153}' -ContentType "application/json"


Response:

{
  "id": 1,
  "number": 153,
  "armstrong": true
}

3️⃣ Get all numbers (GET)
Invoke-RestMethod -Uri http://127.0.0.1:5000/numbers -Method GET


Response:

[
  {
    "id": 1,
    "number": 153,
    "armstrong": true
  }
]

4️⃣ Update a number (PUT)
Invoke-RestMethod -Uri http://127.0.0.1:5000/numbers/1 -Method PUT -Body '{"number":9474}' -ContentType "application/json"


Response:

{
  "id": 1,
  "number": 9474,
  "armstrong": true
}

5️⃣ Delete a number (DELETE)
Invoke-RestMethod -Uri http://127.0.0.1:5000/numbers/1 -Method DELETE


Response:

{
  "message": "Number deleted",
  "number": {
    "id": 1,
    "number": 9474,
    "armstrong": true
  }
}

Notes

Data is stored in-memory — restarting the server will reset it.

Use PowerShell Invoke-RestMethod for Windows or curl for Linux/Mac.

Make sure to use -ContentType "application/json" for POST and PUT requests
