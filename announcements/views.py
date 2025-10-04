from django.shortcuts import render

# Create your views here.
announcements = [
    {"id": 1, "title": "Welcome to IT373",
    "content": (
            "Hello everyone! Welcome to Web Systems & Technologies 2. I'm excited to guide you "
            "through this journey of learning Django and modern web development. "
            "We’ll start with the basics like URLs, views, templates, and static files, and then "
            "gradually move into models, CRUD operations, and full-stack features. "
            "By the end of this course, I want you to feel confident building dynamic websites "
            "with clean design and interactive features. Let's work together and make this semester "
            "both fun and productive!"
        )},
    {"id": 2, "title": "Assignment 3 Released", 
    "content": (
            "I’ve just released Assignment 3, and this is where you’ll start combining everything "
            "you’ve learned so far. You’ll be building a small Django site with a base layout, "
            "a shared navbar, and an announcements section. "
            "On the detail page of each announcement, I want you to add a JavaScript toggle button "
            "so that long content can expand and collapse with a 'Read more' option. "
            "This is similar to what you see on blogs or news websites. "
            "Don’t forget to style it using static CSS and keep your commits clear and frequent "
            "on GitHub. This is great practice for real-world development workflows!"
        )},
]

def home(request):
    return render(request, "announcements/home.html")

def announcement_list(request):
    return render(request, "announcements/list.html", {"announcements": announcements})

def announcement_detail(request, id):
    announcement = next((a for a in announcements if a["id"] == id), None)
    
    if announcement:
        sentences = announcement["content"].split(".")
        first_sentence = sentences[0] + "." if sentences else ""
        rest = ".".join(sentences[1:]).strip()
    else:
        first_sentence = ""
        rest = ""

    return render(request, "announcements/detail.html", {
        "announcement": announcement,
        "first_sentence": first_sentence,
        "rest": rest
    })
