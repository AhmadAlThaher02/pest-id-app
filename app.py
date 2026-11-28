import streamlit as st

st.title("Pest Identification & IPM Advisory")

photo = st.file_uploader(
    "Upload a photo of one insect",
    type=["jpg", "jpeg", "png"]
)

if photo is not None:
    st.image(photo, caption="Uploaded photo")

st.info("Demo version: identification is not available yet")
