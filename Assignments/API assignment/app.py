from flask import *
from flask_cors import CORS
import os
import pymysql
import string
from functions import *

app = Flask(__name__)

malicious_keywords = [
    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "SELECT",
    "UNION",
    "--",
    "<script",
    "</script>"
]

@app.route("/api/signup", methods = ["POST"])
def signup():
    username = request.form["username"]
    email = request.form["email"]
    phone = request.form["phone"]
    password = request.form["password"]
    # email verifier

    split_email = email.split("@")

    if "@" not in email or email.count("@") != 1 or split_email[0] == "" or split_email[1] == "" or "." not in split_email[1]:
        return jsonify({"message":"invalid email address"}), 400

    # password requirements checker

    if len(password) < 8:
        return jsonify({"message":"This password is less than 8 character long"}), 400

    if not any (character.isupper() for character in password) or not any(character.islower() for character in password) or not any(character.isdigit() for character in password) or not any(character in string.punctuation for character in password):
        return jsonify ({"message":"your password doesnt meet some requirements. Make sure its 8 characters long, has an Uppercase letter, Lowercase letter, number and special character"}),400

    # phone number
    if len(phone) != 10:
        return jsonify({"message":"Invalid phone number"}), 400

    # malicious checker
    if any(keyword in username.upper() for keyword in malicious_keywords):
        return jsonify({"message": "Malicious content detected in username"}), 400

    if any(keyword in email.upper() for keyword in malicious_keywords):
        return jsonify({"message": "Malicious content detected in email"}), 400

    hashed_password = hashPassword(password)
    connection = pymysql.connect(host="localhost",user="root",password="",database="ryan_assignment")

    cursor = connection.cursor()

    sql = "INSERT INTO users (username, email, phone, password) VALUES (%s, %s, %s, %s)"

    data = (username, email, phone, hashed_password)

    cursor.execute(sql, data)

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify ({"message":"user created successfully."})

if __name__ == "__main__":
    app.run(debug=True)
