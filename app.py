
from flask import Flask, render_template, request

app = Flask(__name__)


# Tourist attractions for each destination
destinations = {

    "goa": [
        {"name": "Baga Beach", "emoji": "🏖️",
         "description": "Beach activities, nightlife and water sports."},
        {"name": "Calangute Beach", "emoji": "🌊",
         "description": "Relax and enjoy the beautiful coastline."},
        {"name": "Fort Aguada", "emoji": "🏰",
         "description": "Explore the historic Portuguese fort."},
        {"name": "Anjuna Beach", "emoji": "🌴",
         "description": "Enjoy scenic views and beach markets."},
        {"name": "Dudhsagar Falls", "emoji": "💦",
         "description": "Visit the spectacular waterfall."},
        {"name": "Basilica of Bom Jesus", "emoji": "⛪",
         "description": "Discover Goa's famous historic church."}
    ],

    "hyderabad": [
        {"name": "Charminar", "emoji": "🕌",
         "description": "Explore the famous monument and markets."},
        {"name": "Golconda Fort", "emoji": "🏯",
         "description": "Discover the historic fort and architecture."},
        {"name": "Hussain Sagar", "emoji": "🚣",
         "description": "Enjoy the lake and beautiful surroundings."},
        {"name": "Salar Jung Museum", "emoji": "🏛️",
         "description": "Explore art and historical collections."},
        {"name": "Chowmahalla Palace", "emoji": "👑",
         "description": "Visit the beautiful royal palace."},
        {"name": "Ramoji Film City", "emoji": "🎬",
         "description": "Experience movie sets and entertainment."}
    ],

    "bangalore": [
        {"name": "Bangalore Palace", "emoji": "🏰",
         "description": "Discover the palace and its architecture."},
        {"name": "Lalbagh Botanical Garden", "emoji": "🌳",
         "description": "Enjoy beautiful gardens and greenery."},
        {"name": "Cubbon Park", "emoji": "🌿",
         "description": "Relax in a peaceful green space."},
        {"name": "ISKCON Temple", "emoji": "🛕",
         "description": "Visit the beautiful temple."},
        {"name": "Bannerghatta National Park", "emoji": "🦁",
         "description": "Explore wildlife and nature."},
        {"name": "Vidhana Soudha", "emoji": "🏛️",
         "description": "Admire the impressive government building."}
    ]
}


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        destination = request.form.get("destination", "").strip()
        people = int(request.form.get("people", 1))
        days = int(request.form.get("days", 1))
        package = request.form.get("package")

        prices = {
            "Standard": 5000,
            "Premium": 8000,
            "Luxury": 12000
        }

        total_cost = prices[package] * people

        places = destinations.get(destination.lower(), [])

        return render_template(
            "results.html",
            destination=destination,
            people=people,
            days=days,
            package=package,
            total_cost=total_cost,
            places=places,
            selected_places=[],
            selected_view=False
        )

    return render_template("index.html")


@app.route("/select", methods=["POST"])
def select_places():

    destination = request.form["destination"]
    people = int(request.form["people"])
    days = int(request.form["days"])
    package = request.form["package"]
    total_cost = int(request.form["total_cost"])

    places = destinations.get(destination.lower(), [])

    selected_names = request.form.getlist("selected_places")

    selected_places = [
        place for place in places
        if place["name"] in selected_names
    ]

    return render_template(
        "results.html",
        destination=destination,
        people=people,
        days=days,
        package=package,
        total_cost=total_cost,
        places=places,
        selected_places=selected_places,
        selected_view=True
    )


if __name__ == "__main__":
    app.run(debug=True)
