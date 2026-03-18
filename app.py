from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return render_template('index.html')

@app.route('/neueseite')
def neueseite():
    return render_template("neueseite.html")

@app.route("/eingabe", methods=['GET', 'POST'])
def eingabe():
    if request.method == 'GET':
        return render_template("eingabe.html")
    if request.method == 'POST':
        return f"Hallo {request.form['text']}"


if __name__ == '__main__':
    app.run()
