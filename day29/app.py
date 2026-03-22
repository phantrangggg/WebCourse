from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

videos = [
    {
        "id": 1,
        "title": "Python for Beginners",
        "channel": "Code Master",
        "views": 1200,
        "likes": 0
    },
    {
        "id": 2,
        "title": "Top 10 Football Goals",
        "channel": "Football TV",
        "views": 5400,
        "likes": 0
    },
    {
        "id": 3,
        "title": "Minecraft Survival Episode 1",
        "channel": "Gaming World",
        "views": 8900,
        "likes": 0
    },
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/videos")
def video_list():
    return render_template("videos.html", videos=videos)

@app.route("/videos/<int:video_id>", methods=["GET", "POST"])
def video_detail(video_id):
    for video in videos:
        if video["id"] == video_id:

            # Khi mở trang video → tăng view
            if request.method == "GET":
                video["views"] += 1

            # Khi bấm Like → POST
            if request.method == "POST":
                video["likes"] += 1
                # return redirect(url_for("video_detail", video_id=video_id))

            return render_template("video_detail.html", video=video)

    return "Video not found", 404


if __name__ == "__main__":
    app.run(debug=True)
