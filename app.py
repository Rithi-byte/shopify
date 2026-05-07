from flask import Flask, render_template, request

app = Flask(__name__)

PRODUCTS = [
    {
        "name": "Nike Air Zoom Running Shoes",
        "category": "Shoes",
        "tags": ["nike", "shoe", "shoes", "running", "sneakers", "sports"],
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=80",
        "listings": [
            {"platform": "Amazon", "price": 6299, "mrp": 8995, "rating": 4.4, "delivery": "2 days", "url": "https://www.amazon.in/s?k=nike+running+shoes"},
            {"platform": "Flipkart", "price": 5849, "mrp": 8995, "rating": 4.3, "delivery": "Tomorrow", "url": "https://www.flipkart.com/search?q=nike+running+shoes"},
            {"platform": "Myntra", "price": 5499, "mrp": 8995, "rating": 4.5, "delivery": "3 days", "url": "https://www.myntra.com/nike-running-shoes"},
            {"platform": "Ajio", "price": 6090, "mrp": 8995, "rating": 4.2, "delivery": "4 days", "url": "https://www.ajio.com/search/?text=nike%20running%20shoes"},
        ],
    },
    {
        "name": "Apple AirPods Pro 2",
        "category": "Electronics",
        "tags": ["apple", "airpods", "earbuds", "headphones", "audio", "music"],
        "image": "https://images.unsplash.com/photo-1606741965429-8d76ff50bb2f?auto=format&fit=crop&w=900&q=80",
        "listings": [
            {"platform": "Amazon", "price": 21990, "mrp": 24900, "rating": 4.6, "delivery": "Tomorrow", "url": "https://www.amazon.in/s?k=airpods+pro+2"},
            {"platform": "Flipkart", "price": 22499, "mrp": 24900, "rating": 4.5, "delivery": "2 days", "url": "https://www.flipkart.com/search?q=airpods+pro+2"},
            {"platform": "Croma", "price": 21790, "mrp": 24900, "rating": 4.7, "delivery": "Today", "url": "https://www.croma.com/searchB?q=airpods%20pro%202"},
        ],
    },
    {
        "name": "Samsung Galaxy S24",
        "category": "Mobiles",
        "tags": ["samsung", "galaxy", "s24", "mobile", "phone", "android"],
        "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&w=900&q=80",
        "listings": [
            {"platform": "Amazon", "price": 62999, "mrp": 79999, "rating": 4.4, "delivery": "2 days", "url": "https://www.amazon.in/s?k=samsung+galaxy+s24"},
            {"platform": "Flipkart", "price": 61999, "mrp": 79999, "rating": 4.3, "delivery": "Tomorrow", "url": "https://www.flipkart.com/search?q=samsung+galaxy+s24"},
            {"platform": "Croma", "price": 63990, "mrp": 79999, "rating": 4.5, "delivery": "Store pickup", "url": "https://www.croma.com/searchB?q=samsung%20galaxy%20s24"},
        ],
    },
    {
        "name": "Levi's 501 Blue Denim Jacket",
        "category": "Fashion",
        "tags": ["levis", "levi", "denim", "jacket", "fashion", "clothing"],
        "image": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?auto=format&fit=crop&w=900&q=80",
        "listings": [
            {"platform": "Myntra", "price": 3299, "mrp": 5999, "rating": 4.4, "delivery": "3 days", "url": "https://www.myntra.com/denim-jacket"},
            {"platform": "Ajio", "price": 3099, "mrp": 5999, "rating": 4.2, "delivery": "4 days", "url": "https://www.ajio.com/search/?text=denim%20jacket"},
            {"platform": "Amazon", "price": 3490, "mrp": 5999, "rating": 4.1, "delivery": "2 days", "url": "https://www.amazon.in/s?k=denim+jacket"},
        ],
    },
    {
        "name": "Maybelline SuperStay Matte Lipstick",
        "category": "Beauty",
        "tags": ["makeup", "maybelline", "lipstick", "beauty", "cosmetics"],
        "image": "https://images.unsplash.com/photo-1586495777744-4413f21062fa?auto=format&fit=crop&w=900&q=80",
        "listings": [
            {"platform": "Nykaa", "price": 649, "mrp": 799, "rating": 4.5, "delivery": "2 days", "url": "https://www.nykaa.com/search/result/?q=maybelline%20lipstick"},
            {"platform": "Myntra", "price": 699, "mrp": 799, "rating": 4.2, "delivery": "3 days", "url": "https://www.myntra.com/lipstick"},
            {"platform": "Amazon", "price": 639, "mrp": 799, "rating": 4.3, "delivery": "Tomorrow", "url": "https://www.amazon.in/s?k=maybelline+lipstick"},
            {"platform": "Flipkart", "price": 675, "mrp": 799, "rating": 4.1, "delivery": "3 days", "url": "https://www.flipkart.com/search?q=maybelline+lipstick"},
        ],
    },
    {
        "name": "boAt Stone Bluetooth Speaker",
        "category": "Audio",
        "tags": ["boat", "speaker", "bluetooth", "music", "audio"],
        "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?auto=format&fit=crop&w=900&q=80",
        "listings": [
            {"platform": "Amazon", "price": 1799, "mrp": 3990, "rating": 4.2, "delivery": "Tomorrow", "url": "https://www.amazon.in/s?k=boat+stone+speaker"},
            {"platform": "Flipkart", "price": 1699, "mrp": 3990, "rating": 4.3, "delivery": "2 days", "url": "https://www.flipkart.com/search?q=boat+stone+speaker"},
            {"platform": "Croma", "price": 1890, "mrp": 3990, "rating": 4.1, "delivery": "Today", "url": "https://www.croma.com/searchB?q=boat%20speaker"},
        ],
    },
]


def rupees(value):
    return "₹{:,.0f}".format(value)


def score_product(product, query):
    terms = [term.strip().lower() for term in query.split() if term.strip()]
    haystack = " ".join([product["name"], product["category"], *product["tags"]]).lower()
    if not terms:
        return 0
    return sum(2 if term in product["name"].lower() else 1 for term in terms if term in haystack)


def compare(query):
    ranked = sorted(
        [(score_product(product, query), product) for product in PRODUCTS],
        key=lambda item: item[0],
        reverse=True,
    )
    matches = [product for score, product in ranked if score > 0]
    if not matches:
        matches = PRODUCTS[:3]

    selected = matches[0]
    listings = sorted(selected["listings"], key=lambda item: item["price"])
    cheapest = listings[0]
    highest = max(item["price"] for item in listings)
    savings = highest - cheapest["price"]
    return selected, listings, cheapest, savings


@app.template_filter("money")
def money_filter(value):
    return rupees(value)


@app.route("/", methods=["GET", "POST"])
def index():
    query = request.form.get("query", "airpods").strip()
    product, listings, cheapest, savings = compare(query)
    return render_template(
        "index.html",
        query=query,
        product=product,
        listings=listings,
        cheapest=cheapest,
        savings=savings,
        products=PRODUCTS,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5195)
