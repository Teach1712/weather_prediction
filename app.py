from flask import Flask, render_template, request
import json
import urllib.request
import urllib.parse

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/getweather', methods=['POST'])
def weather():
    location = request.form.get('city')

    if not location:
        return render_template('index.html', error="Please enter a city name")

    api = "fda2fe2e7cd36f165e76643647cc6974"

    try:
        city = urllib.parse.quote(location)
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api}"

        source = urllib.request.urlopen(url).read()
        response_data = json.loads(source)

        data = {
            "country_code": response_data["sys"]["country"],
            "location": response_data["name"],
            "temp": f"{round(response_data['main']['temp'] - 273.15, 2)} °C"
        }

        return render_template("index.html", data=data)

    except Exception as e:
        print(e)  # IMPORTANT for debugging
        return render_template("index.html", error="Invalid city name")

if __name__ == "__main__":
    app.run(debug=True)
