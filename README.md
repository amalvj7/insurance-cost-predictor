# Health Insurance Cost Predictor

This project predicts health insurance costs using machine learning models and a Streamlit web interface.

## Project Structure
- `app/` - Contains the Streamlit app and prediction helper code
- `app/artifacts/` - Contains trained model and scaler files
- `jupyter_notebook/` - Contains all development notebooks (data processing, model training, evaluation)

## Workflow
1. **Data Preparation:**
   - Data is loaded and preprocessed in the Jupyter notebooks.
   - Encoding, cleaning, and feature engineering are performed.
2. **Model Training:**
   - Two models are trained:
     - One for people with age > 25
     - One for people with age ≤ 25 (with additional `genetical_risk` feature)
   - Models are tested, accuracy and errors are evaluated.
   - Special handling for age ≤ 25 due to error patterns; additional data was collected and used.
3. **Deployment:**
   - Both models are integrated in the Streamlit app (`app/main.py`).
   - The app automatically selects the correct model based on age and uses `genetical_risk` for younger users.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   cd app
   streamlit run main.py
   ```

## Notebooks
All development, data processing, and model training steps are documented in the `jupyter_notebook/` folder.

## Author Notes
- The project was built to address prediction errors for users under 25 by training a separate model and collecting additional data.
- Streamlit is used for the web interface, connecting both models for seamless prediction.
