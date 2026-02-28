from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

dresses = [
    {"name": "Red Party Gown", "occasion": "party", "color": "red", "image": "red party.jpg"},
    {"name": "Black Party Dress", "occasion": "party", "color": "black", "image": "black_party.jpg"},
    {"name": "Blue Casual Kurti", "occasion": "casual", "color": "blue", "image": "blue_kurti.jpg"},
    {"name": "Yellow Casual Dress", "occasion": "casual", "color": "yellow", "image": "yellow_casual.jpg"},
    {"name": "Green Office Kurti", "occasion": "party", "color": "green", "image": "green_party.jpg"},
    {"name": "Black Office Dress", "occasion": "office", "color": "black", "image": "black_office.jpg"},
    {"name": "Pink Wedding Lehenga", "occasion": "wedding", "color": "pink", "image": "pink_lehenga.jpg"},
    {"name": "Red Wedding Saree", "occasion": "wedding", "color": "red", "image": "red_saree.jpg"}
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    data = request.json

    occasion = data["occasion"].lower()
    color = data["color"].lower()

    result = []

    for d in dresses:
        if d["occasion"] == occasion and d["color"] == color:
            result.append(d)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
