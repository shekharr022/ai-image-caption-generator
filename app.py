import streamlit as st
import openai
from PIL import Image
from dotenv import load_dotenv
import os
import io

# Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("🖼️ AI Image Caption Generator")
st.write("Upload an image and get an AI-generated caption.")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    if st.button("Generate Caption"):
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        image_bytes = buffer.getvalue()

        prompt = "Describe the content of this image in a single sentence."

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert image captioning assistant."},
                    {"role": "user", "content": prompt}
                ]
            )
            caption = response.choices[0].message["content"]
            st.success(f"Caption: {caption}")
        except Exception as e:
            st.error(f"Error: {e}")
