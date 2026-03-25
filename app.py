from flask import Flask, render_template
import requests
import os

app = Flask(__name__)

ACCESS_KEY = os.getenv("UNSPLASH_KEY")
if not ACCESS_KEY:
    raise ValueError("UNSPLASH_KEY environment variable not set")

CATEGORIES = ["nature", "technology", "people", "food", "travel"]# categories that are already defined

#a function that handles getting the photos 
def get_photos(category):
    url = "https://api.unsplash.com/search/photos"

    params = {
        "query": category,
        "per_page": 12,
        "client_id": ACCESS_KEY
    }

    try:#handles API calles and error handdling in the app
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("results", [])
    except Exception as e:
        print("Error fetching images:", e)
        return []


@app.route('/')
def home():
    return render_template("index.html", categories=CATEGORIES)


@app.route('/category/<name>')
def category(name):
    photos = get_photos(name)
    return render_template(
        "gallery.html",
        photos=photos,
        category=name,
        categories=CATEGORIES
    )


if __name__ == '__main__':
    app.run(debug=True)