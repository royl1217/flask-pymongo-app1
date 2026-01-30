import os
from flask import Flask, render_template, request, redirect,  url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# Access specific environment variables
MONGO_URI = os.getenv('MONGO_URI')

# MongoDB connection (replace with your connection string)
client = MongoClient(MONGO_URI)
db = client['githubDemo']
collection = db['items']

@app.route("/")
def index():
  items = list(collection.find())
  return render_template("index.html", items=items)

@app.route("/add", methods=["POST"])
def add_item():
  name = request.form.get("name")
  if name:
    collection.insert_one({"name": name})
  return redirect(url_for("index"))

@app.route("/edit/<id>")
def edit_page(id):
  item = collection.find_one({"_id": ObjectId(id)})
  return render_template("edit.html", item=item)

@app.route("/update/<id>", methods=["POST"])
def update_item(id):
  new_name = request.form.get("name")
  collection.update_one({"_id": ObjectId(id)}, {"$set": {"name": new_name}})
  return redirect(url_for("index"))

@app.route("/delete/<id>")
def delete_item(id):
  collection.delete_one({"_id": ObjectId(id)})
  return redirect(url_for("index"))

if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)








