from fastapi import FastAPI
app=FastAPI()
@app.get("/")

def read_root():
    return {"message":"welcome to fastapi"}
@app.get("/name")

def read_name():
    return {"name":"vijaya"}

@app.get("/weather")

def read_weather(city:str):
    return{"city":city,
           "temperature":28,
           "condition":"sunny"}
    from fastapi import FastAPI

app = FastAPI()

@app.get("/weather")
def get_weather(city: str):
    return {
        "city": city,
        "temperature": 28,
        "condition": "Sunny"
    }

After deploying it on Render, students can test:

https://your-app.onrender.com/weather?city=Hyderabad

The API returns:

{
    "city": "Hyderabad",
    "temperature": 28,
    "condition": "Sunny"
}
4. Connect Streamlit to FastAPI

Create another file:

streamlit_app.py

Install:

pip install streamlit requests

Then:

import streamlit as st
import requests

st.title("Weather App")

city = st.text_input("Enter city")

if st.button("Get Weather"):
    url = "https://your-app.onrender.com/weather"

    response = requests.get(url, params={"city": city})

    data = response.json()

    st.write("City:", data["city"])
    st.write("Temperature:", data["temperature"], "°C")
    st.write("Condition:", data["condition"])

Now the student enters:

Hyderabad

and clicks:

Get Weather

Streamlit sends the request to the FastAPI URL on Render and displays the response.

5. Final architecture to explain
                 GitHub
                /      \
               ↓        ↓
        Render          Streamlit
          ↓                ↓
     FastAPI API       User Interface
          ↑                ↓
          └──── HTTP ──────┘

So your next session can be structured as:

Recap Swagger UI
Why deploy an API?
What is Render?
Deploy FastAPI on Render
Get the live API URL
What is Streamlit?
Create Streamlit UI
Connect Streamlit → FastAPI
Test the complete application
Explain GitHub + Render + Streamlit connection

If you want, I can 
take you through the actual Render deployment step-by-step first, using the same FastAPI project you were working on yesterday, and then we can 
build the Streamlit frontend.

Absolutely. For your FastAPI + Streamlit demonstration, let's make a medium-level professional Streamlit interface with a sidebar, navigation, input fields, buttons, and a connection to your deployed FastAPI backend.

1. Install Streamlit

In your VS Code terminal:

pip install streamlit requests
2. Create streamlit_app.py

Use this complete code:

import streamlit as st
import requests

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️",
    layout="wide"
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌤️ Weather App")

st.sidebar.write("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Home", "Weather", "About"]
)

st.sidebar.divider()

st.sidebar.info(
    "This application uses Streamlit as the frontend "
    "and FastAPI as the backend."
)

# ---------------- HOME PAGE ----------------

if page == "Home":

    st.title("🌤️ Weather Application")

    st.subheader("Welcome!")

    st.write(
        """
        This application demonstrates how Streamlit and FastAPI
        can work together.

        **Streamlit → Frontend**

        **FastAPI → Backend**

        **Render → Deployment**
        """
    )

    st.success("Application is running successfully!")

# ---------------- WEATHER PAGE ----------------

elif page == "Weather":

    st.title("🌦️ Check Weather")

    st.write("Enter a city name to get weather information.")

    city = st.text_input(
        "Enter City Name",
        placeholder="Example: Hyderabad"
    )

    if st.button("Get Weather"):

        if city:

            # Replace this with your actual Render URL
            url = "https://your-fastapi-app.onrender.com/weather"

            try:

                response = requests.get(
                    url,
                    params={"city": city}
                )

                if response.status_code == 200:

                    data = response.json()

                    st.success("Weather information received!")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "City",
                            data["city"]
                        )

                    with col2:
                        st.metric(
                            "Temperature",
                            f'{data["temperature"]} °C'
                        )

                    with col3:
                        st.metric(
                            "Condition",
                            data["condition"]
                        )

                else:
                    st.error("Unable to get weather information.")

            except requests.exceptions.RequestException:
                st.error(
                    "Could not connect to the FastAPI server."
                )

        else:

            st.warning("Please enter a city name.")

# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.title("ℹ️ About")

    st.write(
        """
        ### Technology Used

        - 🐍 Python
        - ⚡ FastAPI
        - 🎨 Streamlit
        - 🚀 Render
        - 📦 GitHub
        - 🌐 HTTP

        ### Application Architecture

        Streamlit acts as the frontend.

        FastAPI acts as the backend API.

        Render hosts the FastAPI application.

        GitHub stores the project source code.
        """
    )

    st.info(
        "Streamlit sends HTTP requests to the FastAPI backend "
        "and displays the response to the user."
    )



             
