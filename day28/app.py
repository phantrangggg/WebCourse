from flask import Flask, render_template

app = Flask(__name__)

videos = [
    {"id": 1, "title": "Python for Beginners", "channel": "Code Master", "views": 1200},
    {"id": 2, "title": "Top 100 Football Goals", "channel": "Football TV", "views": 5400},
    {"id": 3, "title": "Minecraft Survival Episode 1", "channel": "Gaming World", "views": 8900},
    {"id": 4, "title": "AAA", "channel": "Football TV", "views": 5400},
    {"id": 5, "title": "BBB", "channel": "Gaming World", "views": 8900}
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/videos")
def video_list():
    return render_template("videos.html", videos=videos)

@app.route("/videos/<int:video_id>")
def video_detail(video_id):
    for video in videos:
        if video["id"] == video_id:
            video["views"] += 1
            return render_template("video_detail.html", video=video)
    return "Video not found", 404

if __name__ == "__main__":
    app.run(debug=True)
