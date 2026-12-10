import streamlit as st
from identifier import identify

CONFIDENCE_THRESHOLD = 0.85

st.title("Pest Identification & IPM Advisory")

photo = st.file_uploader(
    "Upload a photo of one insect",
    type=["jpg", "jpeg", "png"]
)

if photo is not None:
    st.image(photo, caption="Uploaded photo")

    if st.button("Identify"):
        result = identify(photo)

        if result["confidence"] >= CONFIDENCE_THRESHOLD:
            st.success(
                f"Result: {result['species']} "
                f"({result['confidence']:.0%})"
            )
        else:
            st.warning("Uncertain result. Please ask a specialist to confirm.")

st.info("Demo version: identification is not available yet")
