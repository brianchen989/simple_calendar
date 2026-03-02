from flask import Flask,render_template
app = Flask(__name__)
@app.route('/')
def index():
    title = "try flask"
    song = ["never gonna give you up","never gonna let you down","never gonna run around and desert you"]
    return render_template("index.html", title=title,song=song)
if __name__ == "__main__":
    app.run(debug=True,port=5000,host='0.0.0.0')