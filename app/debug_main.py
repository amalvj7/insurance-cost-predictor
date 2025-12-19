import streamlit as st
import traceback

st.write("App is loading...")

try:
    from prediction_helper import predict
    st.write("✓ prediction_helper loaded")
    
    # Rest of your code
    st.title('Health Insurance Cost Predictor')
    st.write("✓ UI is working!")
    
except Exception as e:
    st.error(f"ERROR: {str(e)}")
    st.code(traceback.format_exc())
