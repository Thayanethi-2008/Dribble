from django.shortcuts import render

STUDENT_NAME = "Your Name"
REGISTER_NUMBER = "Your Register Number"

SHOTS = [
    {"title": "Mountain sunrise", "designer": "Asha Raman", "image": "shot1.svg", "views": "3,985", "comments": 17, "likes": 264},
    {"title": "Analytics dashboard", "designer": "Kiran Dev", "image": "shot2.svg", "views": "2,602", "comments": 23, "likes": 186},
    {"title": "Neon city", "designer": "Meera Nair", "image": "shot3.svg", "views": "2,369", "comments": 8, "likes": 178},
    {"title": "Coffee app", "designer": "Pixel Mango", "image": "shot4.svg", "views": "2,025", "comments": 6, "likes": 160},
    {"title": "Geometric poster", "designer": "Arjun Iyer", "image": "shot5.svg", "views": "1,872", "comments": 8, "likes": 148},
    {"title": "Task planner", "designer": "Studio Neem", "image": "shot6.svg", "views": "2,167", "comments": 9, "likes": 134},
    {"title": "Space rocket", "designer": "Divya Menon", "image": "shot7.svg", "views": "1,371", "comments": 9, "likes": 127},
    {"title": "Floral pattern", "designer": "Rahul Sen", "image": "shot8.svg", "views": "728", "comments": 3, "likes": 118},
]


def home(request):
    query = request.GET.get("q", "").strip()
    shots = [
        s for s in SHOTS
        if query.lower() in f"{s['title']} {s['designer']}".lower()
    ]
    return render(request, "clone/index.html", {
        "shots": shots,
        "query": query,
        "student_name": STUDENT_NAME,
        "register_number": REGISTER_NUMBER,
    })