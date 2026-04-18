from flask import Flask, render_template
from controllers.profile_controller import profile

app = Flask(__name__)

@app.route('/')
def index():
    developer = profile()
    return render_template('index.html', developer=developer)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)