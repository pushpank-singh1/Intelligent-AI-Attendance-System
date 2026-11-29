import streamlit as st

# style for home bg
def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    color: #302D2D !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

# style for dashboard bg
def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #A6AFFF !important;
                    color: #302D2D !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    
# overwrite streamlit original styling
def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;  
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}

            /* Input box container */
            div[data-testid="stTextInput"] div[data-baseweb="input"] {
                background-color: #FFFFFF !important;
                border: 2px solid #4F8BF9 !important;
                border-radius: 12px !important;
            }

            /* Actual input field */
            div[data-testid="stTextInput"] input {
                background-color: #FFFFFF !important;
                color: #222222 !important;
                -webkit-text-fill-color: #222222 !important;
            }

            /* Placeholder */
            div[data-testid="stTextInput"] input::placeholder {
                color: #777777 !important;
                -webkit-text-fill-color: #777777 !important;
                opacity: 1 !important;
            }

            /* Input focus */
            div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
                border: 2px solid #5865F2 !important;
                box-shadow: 0 0 0 2px rgba(88, 101, 242, 0.15) !important;
            }
        </style>  

                """
            ,unsafe_allow_html=True)