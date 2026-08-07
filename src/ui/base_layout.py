import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: linear-gradient(135deg, #7C83FB 0%, #5865F2 50%, #3B37C4 100%) !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#1E1B4B !important;
                    padding:2.5rem !important;
                    border-radius: 2.5rem !important;
                    box-shadow: 0 20px 45px rgba(0,0,0,0.35) !important;
                    transition: transform 0.3s ease, box-shadow 0.3s ease !important;
                    }

                .stApp div[data-testid="stColumn"]:hover{
                    transform: translateY(-8px) !important;
                    box-shadow: 0 28px 55px rgba(0,0,0,0.45) !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@600..800&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400..700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Space Grotesk', sans-serif !important;
                font-weight: 700 !important;
                font-size: 3.5rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
                color: #1E1B4B !important;
            }
                

            h2 {
                font-family: 'Space Grotesk', sans-serif !important;
                font-weight: 700 !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
                color: #1E1B4B !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
                color: #1E1B4B !important;
            }

            /* --- Catchy brand styling for ATTENDENCE IQ logo text --- */
            div[style*="gap:10px"] h2,
            div[style*="flex-direction:column"] h1 {
                font-family: 'Baloo 2', sans-serif !important;
                font-weight: 800 !important;
                letter-spacing: -0.5px !important;
                background: linear-gradient(90deg, #EB459E, #E0E3FF) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                color: transparent !important;
            }

            /* --- Catchy brand styling for "Your Enrolled Subjects" --- 
                 Targets the row that has an h2 sitting next to a primary button
                 (i.e. the "Enroll in Subject" row) without touching any other file */
            div[data-testid="stHorizontalBlock"]:has(h2):has(button[kind="primary"]) h2 {
                font-family: 'Baloo 2', sans-serif !important;
                font-weight: 800 !important;
                letter-spacing: -0.5px !important;
                background: linear-gradient(90deg, #5865F2, #EB459E) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                color: transparent !important;
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out, box-shadow 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out, box-shadow 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out, box-shadow 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05) !important;
                box-shadow: 0 8px 20px rgba(0,0,0,0.25) !important;
                }
        </style>  

                """
            ,unsafe_allow_html=True)