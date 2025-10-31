import streamlit as st
import ollama
from PIL import Image
import io

# Page Configuration
st.set_page_config(
    page_title= "Llama OCR",
    page_icon = "sdf",
    layout = "wide",
    initial_sidebar_state="expanded"
)

# title and descrption in main area
st.title("-- Llama OCR ")

# Add clear button to top right
col1, col2 = st.columns([6,1])

with col2:
    if st.button(" Clear -"):
        if 'ocr_result' in st.session_state:
            del st.session_state['ocr_result']
        st.rerun()
st.markdown('<p style= "margin-top: -20px;"> Extracte structured text from image using Llama 3.2 Vision!</p>', unsafe_allow_html=True)
st.markdown("----")

# Move updload controls to sidbar

with st.sidebar:
    st.header("Upload Image")
    uploaded_file = st.file_uploader("Choosean image....",type = ['png', 'jpg', 'jpeg'])

    if uploaded_file is not None:
        # Display  the uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption = "Uploaded Image")

        if st.button("Extract Text 0", type="primary"):
            with st.spinner("Processing image ...."):
                try:
                    # response = ollama.chat(
                    #     model = 'llama3.2-vision',
                    #     messages = [{
                    #         'role': 'user',
                    #         'content': """Analyze the text in the provided image.
                    #          Extract all the reable content and present it in a strutured Markdown
                    #           format that is clear, concise and well-organised. Ensure proper formatting (e.g., heading,
                    #           lists or code block) as necessary to represnt the content effectively. """,
                    #         'images': [uploaded_file.getvalue()]
                    #     }]
                    # )

                    response = ollama.chat(
                    model='llama3.2-vision',
                    messages=[{
                        'role': 'user',
                        'content': 'What is in this image?',
                        'images': [r'C:\Users\hp\OneDrive\Pictures\Screenshots\Screenshot 2025-05-19 233418.png']
                    }]
                )




                    st.session_state['ocr_result'] = response['message']['content']
                except Exception as e:
                    st.error(f"Error in processing image: {e}")

# Main content area for results
if 'ocr_result' in st.session_state:
    st.markdown(st.session_state['ocr_result'])
else:
    st.info("Upload an image and click")

#footer
st.markdown("----")
st.markdown("Made with learning")