from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/fortnite')
def fortnite():
    return render_template('fortnite.html')

@app.route('/sports')
def sports():
    return render_template('sports.html')

@app.route('/lol')
def lol():
    return render_template('lol.html')

@app.route('/fc_mobile')
def fc_mobile():
    return render_template('fc_mobile.html')


if __name__ == '__main__':
    app.run(debug=True)