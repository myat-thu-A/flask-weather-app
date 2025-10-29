from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# English ➜ Burmese Translation
burmese_desc = {
    "Clear Sky": "မိုးကြည်တယ် ☀️",
    "Few Clouds": "မိုးအနည်းငယ် ☁️",
    "Scattered Clouds": "မိုးကပ်ပြန့်နေတယ် 🌥️",
    "Broken Clouds": "မိုးတိမ်များတယ် ☁️☁️",
    "Shower Rain": "မိုးသွန်းတယ် 🌧️",
    "Rain": "မိုးရွာတယ် ☔",
    "Thunderstorm": "မုန်တိုင်းဖြစ်တယ် ⛈️",
    "Snow": "နှင်းကျတယ် ❄️",
    "Mist": "မြူအုပ်တယ် 🌫️" 
}

@app.route('/', methods=['GET', 'POST'])
def index():
    weather = None
    error = None

    if request.method == 'POST':
        city = request.form.get('city')
        api_key = "f6afc0e67a67ff3cd91f5adc4888f34f"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url)
            data = response.json()
            print("Request URL:", url) # Debugging info
            print("API Response;", data)

            if data.get('cod') == 401:
                error = "❌ Invalid API key. Please activate your key from OpenWeatherMap dashboard."
            elif data.get('cod') == 404:
                error = f"⚠️ City '{city}' not found. Please check the spelling."
            elif str(data.get('cod')) == "200":
                print("Successful API call") # Debugging info
                eng_desc = data["weather"][0]["description"].title()
                mya_desc = burmese_desc.get(eng_desc, eng_desc)  # မသိတဲ့အမျိုးအစားဆိုရင် English ပြ
                weather = {
                    "city": data["name"],
                    "temperature": data["main"]["temp"],
                    "description": mya_desc,
                    "icon": data["weather"][0]["icon"]
                }
            else:
                error = "⚠️ Something went wrong. Please try again later."

        except Exception as e :
            error = f"Error:{e}"

    return render_template('index.html', weather=weather, error=error)

if __name__ == '__main__':
    app.run(debug=True)
