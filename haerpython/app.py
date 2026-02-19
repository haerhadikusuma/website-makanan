from flask import Flask, render_template, request, redirect, session
from pymongo import MongoClient
from bson.objectid import ObjectId
app = Flask(__name__)
app.secret_key = "rahasia"

# Koneksi MongoDB Atlas
uri = "mongodb+srv://haerhadi906_db_user:kuranten123@cluster0.dw4n9ff.mongodb.net/?appName=Cluster0"

client = MongoClient(uri)
db = client["website_makanan"]
collection = db["pesanan"]


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/pesan", methods=["POST"])
def pesan():
    nama = request.form["nama"]
    makanan = request.form["makanan"]

    collection.insert_one({
        "nama": nama,
        "makanan": makanan
    })

    return redirect("/")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "123":
            session["admin"] = True
            return redirect("/admin")
        else:
            return "Login gagal!"

    return render_template("login.html")

@app.route("/admin")
def admin():
    if not session.get("admin"):
        return redirect("/login")

    data = list(collection.find())
    return render_template("admin.html", data=data)

@app.route("/hapus/<id>")
def hapus(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect("/admin")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
