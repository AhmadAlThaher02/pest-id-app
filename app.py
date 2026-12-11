import streamlit as st
from identifier import identify
from rules import get_advice

CONFIDENCE_THRESHOLD = 0.70

st.title("Pest Identification & IPM Advisory")

photo = st.file_uploader(
    "Upload a photo of one insect",
    type=["jpg", "jpeg", "png"]
)

if photo is not None:
    st.image(photo, caption="Uploaded photo")

    st.subheader("About the situation")

    facility = st.selectbox(
        "Facility type",
        ["Select...", "Food storage / warehouse", "Food processing",
         "Pharmaceutical", "Other industrial"]
    )
    location = st.selectbox(
        "Where was the insect found?",
        ["Select...", "In stored product", "On packaging",
         "Floor or walls", "In a trap", "On equipment", "Other"]
    )
    quantity = st.radio(
        "How many insects were seen?",
        ["One", "A few", "Many"],
        horizontal=True
    )
    action_taken = st.selectbox(
        "Action already taken",
        ["None", "Cleaning", "Chemical treatment", "Other"]
    )
    notes = st.text_area("Other notes (optional)")

    if st.button("Identify"):
        if facility == "Select..." or location == "Select...":
            st.warning("Please answer the facility and location questions.")
        else:
            result = identify(photo)

            if result["confidence"] >= CONFIDENCE_THRESHOLD:
                st.success(
                    f"Result: {result['species']} "
                    f"({result['confidence']:.0%})"
                )

                st.subheader("Preliminary IPM recommendations")
                advice = get_advice(result["species"], location, quantity)
                if advice is None:
                    st.info("No advice is available for this species yet.")
                else:
                    for line in advice:
                        st.write("- " + line)
                st.caption(
                    "Preliminary guidance only. Confirm with a "
                    "qualified specialist before taking action."
                )
            else:
                st.warning(
                    "Uncertain result. Please ask a specialist to confirm."
                )

            st.subheader("Your answers")
            st.write(f"**Facility:** {facility}")
            st.write(f"**Found:** {location}")
            st.write(f"**Quantity:** {quantity}")
            st.write(f"**Action taken:** {action_taken}")
            if notes:
                st.write(f"**Notes:** {notes}")

st.info("Demo version: identification is not available yet")
