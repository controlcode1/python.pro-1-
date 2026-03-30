import requests
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from flask import Flask, request, jsonify
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# إعدادات API
api_key = "YOUR_API_KEY"  # استبدل بـ API Key الخاص بك
city = "Baghdad"
date = "2019-12-12"
url = f"http://api.weatherapi.com/v1/history.json?key={api_key}&q={city}&dt={date}"

# جمع البيانات
response = requests.get(url)
data = response.json()

# معالجة البيانات
weather_data = data['forecast']['forecastday'][0]['day']
df = pd.DataFrame([weather_data])

# استخراج المعلومات المهمة
temperature = df['avgtemp_c'][0]
humidity = df['avghumidity'][0]
condition = data['current']['condition']['text']

# تطوير نموذج ذكاء اصطناعي (افتراضي للتوضيح)
historical_data = {
    'temp_max': [30, 28, 25, 32],
    'temp_min': [20, 18, 15, 22],
    'humidity': [60, 70, 65, 75],
    'avg_temp': [25, 24, 22, 27]
}

historical_df = pd.DataFrame(historical_data)
X = historical_df[['temp_max', 'temp_min', 'humidity']]
y = historical_df['avg_temp']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LinearRegression()
model.fit(X_train, y_train)

# التنبؤ بمتوسط درجة الحرارة
predicted_temp = model.predict([[30, 20, 60]])
print(f"التنبؤ بمتوسط درجة الحرارة: {predicted_temp[0]}°C")

# إنشاء واجهة مستخدم باستخدام Flask
app = Flask(__name__)

@app.route('/weather', methods=['GET'])
def get_weather():
    return jsonify(data)

# تقديم التقارير باستخدام ReportLab
def create_report(temperature, humidity, condition):
    c = canvas.Canvas("weather_report.pdf", pagesize=letter)
    c.drawString(100, 750, "Weather Report")
    c.drawString(100, 730, f"Average Temperature: {temperature}°C")
    c.drawString(100, 710, f"Humidity: {humidity}%")
    c.drawString(100, 690, f"Condition: {condition}")
    c.save()

# استدعاء دالة إنشاء التقرير
create_report(temperature, humidity, condition)

if name == '__main__':
    app.run(debug=True)