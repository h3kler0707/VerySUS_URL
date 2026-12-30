import requests
import streamlit as st

API_URL = "https://very-sus-url.vercel.app"

st.title("very-sus-URL")

with st.form("url_shortener_form"):
    destination_url = st.text_input("Destination URL", placeholder="https://example.com")
    custom_name = st.text_input("Custom Name", placeholder="my custom name. Don't use / or : ")
    submitted = st.form_submit_button("Get My Custom URL")

if submitted:
    if not destination_url:
        st.warning("Please enter a destination URL.")
    elif not custom_name or "/" in custom_name or ":" in custom_name:
        st.warning("Please enter custom name. Don't use / or :")
    else:
        if not destination_url.startswith(("http://","https://")):
            destination_url = "https://"+destination_url
        payload = {
            "source_url": destination_url,
            "custom_name": custom_name,
        }

        try:
            response = requests.post(API_URL+"/register", json=payload)

            if response.status_code in (200, 201):
                data = response.json()
                new_url = data.get("url")
                st.success("Your custom URL is ready!")
                st.code("very-sus-url.vercel.app/"+new_url, language="text")
            else:
                st.error(f"Error {response.status_code}: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the FastAPI server.")
st.markdown(
    """
    <div style="text-align: center; color: grey; font-size: 12px; margin-top: 50px;">
        made with ♥ by h3kler
        github.com/h3kler0707
    </div>
    """,
    unsafe_allow_html=True
)
