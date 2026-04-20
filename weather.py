import tkinter as tk
import requests
import time

def getweather(event=None):
    city = textfield.get()

    url = f"https://api.openweathermap.org/data/2.5/weather?q=Victoria Falls&appid=71534c63ade260befdc6bb4598e2066c&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        condition = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind_speed = data["wind"]["speed"]

        final_info = f"{condition}\n{temp}°C"

        final_data = (
            f"Feels Like: {feels_like}°C\n"
            f"Humidity: {humidity}%\n"
            f"Pressure: {pressure} hPa\n"
            f"Wind Speed: {wind_speed} m/s"
        )

        label1.config(text=final_info)
        label2.config(text=final_data)

    else:
        label1.config(text="Error")
        label2.config(text="City not found")


canvas = tk.Tk()
canvas.geometry("600x500")
canvas.title("Weather App")

t = ("poppins", 30, "bold")

textfield = tk.Entry(canvas, font=t)
textfield.pack(pady=20)
textfield.focus()
textfield.bind('<Return>', getweather)

label1 = tk.Label(canvas, font=t)
label1.pack()

label2 = tk.Label(canvas, font=("poppins", 15))
label2.pack()

canvas.mainloop()