import streamlit as st
from PIL import Image
import requests
import io

st.set_page_config(
    page_title="Background Remover",
    page_icon="🖼️",
    layout="centered"
)

st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8f4f8 100%);
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #4299e1 0%, #3182ce 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        box-shadow: 0 8px 20px rgba(66, 153, 225, 0.3);
        transform: translateY(-2px);
    }
    h1 {
        background: linear-gradient(135deg, #2d3748 0%, #4299e1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #4a5568;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1>Background Remover</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Remove backgrounds from your images easily</p>", unsafe_allow_html=True)

api_key = st.text_input(
    "Enter your remove.bg API Key",
    type="password",
    help="Paste your API key from remove.bg"
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg", "webp"],
    help="Drag and drop or click to upload"
)

if uploaded_file and api_key:
    input_image = Image.open(uploaded_file)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original")
        st.image(input_image, use_container_width=True)
    
    if st.button("🎨 Remove Background", type="primary"):
        with st.spinner("Processing... Please wait"):
            try:
                uploaded_file.seek(0)
                
                response = requests.post(
                    'https://api.remove.bg/v1.0/removebg',
                    files={'image_file': uploaded_file.read()},
                    data={'size': 'auto'},
                    headers={'X-Api-Key': api_key},
                )
                
                if response.status_code == 200:
                    output_image = Image.open(io.BytesIO(response.content))
                    st.session_state['processed_image'] = output_image
                    st.success("Background removed successfully!")
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    if 'processed_image' in st.session_state:
        with col2:
            st.subheader("Processed")
            st.image(st.session_state['processed_image'], use_container_width=True)
        
        buf = io.BytesIO()
        st.session_state['processed_image'].save(buf, format='PNG')
        byte_im = buf.getvalue()
        
        st.download_button(
            label="⬇️ Download Image",
            data=byte_im,
            file_name=f"removed_background_{uploaded_file.name.split('.')[0]}.png",
            mime="image/png"
        )

elif not api_key:
    st.info("🔑 Please enter your API key to continue")
    st.markdown("Get your free API key from [remove.bg](https://remove.bg/api)")
else:
    st.info("👆 Upload an image to get started")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #718096; font-size: 0.9rem;'>Made with Python & Streamlit</p>", unsafe_allow_html=True)