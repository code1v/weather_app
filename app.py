from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "54107319ef8a477db5e163049251908" 
BASE_URL = "http://api.weatherapi.com/v1/current.json"
@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None

    if request.method == "POST":
        city = request.form["city"].strip()  
        url = f"{BASE_URL}?key={API_KEY}&q={city}"

        try:
            response = requests.get(url)
            data = response.json()
            print("DEBUG API Response:", data)  
            if response.status_code == 200 and "error" not in data:
                weather_data = {
                    "city": data["location"]["name"],
                    "country": data["location"]["country"],
                    "temperature": data["current"]["temp_c"],
                    "condition": data["current"]["condition"]["text"],
                    "icon": data["current"]["condition"]["icon"]
                }
            else:
                
                weather_data = {
                    "error": data.get("error", {}).get("message", "City not found!")
                }

        except Exception as e:
            weather_data = {"error": f"Request failed: {str(e)}"}

    return render_template("index.html", weather=weather_data)


if __name__ == "__main__":
    app.run(debug=True)
