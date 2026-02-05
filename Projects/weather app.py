import tkinter as tk
import requests # sends requests to websites to get data. used in weather apps,stock app,AI chatbot

API_KEY="1807f50f1383713e3f7edac1914c2b98" # identifies you to the weather server.Used in google maps,payment gateways,social media login

def get_weather(): #function for button click. button click in games , login verifications,form submissions
    city=city_entry.get() # the city which is typed by the users or to get the city name from the users.Used in login username,search bar,feedback form 

    if city=="": #prevents empty input error. form validations in all apps
        result_label.config(text="Please enter a city name")
        return
    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric" #creates the link to requests data.used any api apps
    response=requests.get(url) #sends requests to the server.used in + sending login info , fecthing live updates 
    data=response.json() # converts server response into python dictionary 

    if data["cod"]==300: #check the request , error handling in all apps
        temparature=data["main"]["temp"]
        condition=data["weather"][0]["description"]
        humidity=data["main"]["humidity"]
        wind_speed=data["wind"]["speed"]

        result=f"Temparature: {temparature}°C\n"
        result+=f"Condition: {condition}\n"
        result+=f"Humidity: {humidity}%\n"
        result+=f"Wind Speed: {wind_speed} m/s"

        result_label.config(text=result) #updates text on screen , showing scores
    else:
        result_label.config(text="City not found!")

root=tk.Tk() # creates the main window , used every tkinter app
root.title("Weather app")
root.geometry("800x700")

title_lable=tk.Label(root,text="Simple Weather App",font=("Century",12)) #display text , used in titles outputs and instructions
title_lable.pack(pady=10) 

city_entry=tk.Entry(root,font=("Century",15))
city_entry.pack(pady=10)

get_button=tk.Button(root,text="Get weather",font=("Century",14),command=get_weather)
get_button.pack(pady=10)

result_label=tk.Label(root,text="",font=("Century",14),justify="left")
result_label.pack(pady=20)

root.mainloop()


