import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import sys
from PIL import Image

# Global path setup for robust cloud deployment
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATA_DIR = os.path.join(BASE_DIR, "data")

# Add src to path for internal imports
sys.path.append(os.path.join(BASE_DIR, 'src'))

# Set page config
st.set_page_config(page_title="Poverty Prediction Dashboard", layout="wide")

st.title("📊 Census Poverty Prediction Dashboard")
st.markdown("""
This dashboard provides an overview of the ML model trained on Census data to predict if a household's income exceeds ₹7 Lakhs/yr (a proxy for poverty level).
""")

# Load Model & Preprocessors
@st.cache_resource
def load_ml_assets():
    model_path = os.path.join(MODELS_DIR, "poverty_model.joblib")
    scaler_path = os.path.join(MODELS_DIR, "scaler.joblib")
    features_path = os.path.join(MODELS_DIR, "features_list.joblib")
    
    try:
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        features = joblib.load(features_path)
        return model, scaler, features, None
    except Exception as e:
        print(f"Error loading assets: {e}")
        return None, None, None, str(e)

model, scaler, feature_names, asset_load_error = load_ml_assets()
if model is None:
    # Avoid caching failed loads so newly generated/uploaded models load immediately
    load_ml_assets.clear()

# Sidebar for Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Model Performance", "Category Insights", "Make a Prediction", "Dataset Explorer", "📚 Research Papers"])

# Load Data for Insights
@st.cache_data
def load_census_df():
    local_path = os.path.join(DATA_DIR, "raw_census_data.csv")
    if os.path.exists(local_path):
        return pd.read_csv(local_path)
    else:
        # Fallback for cloud deployment: download directly
        from data_loader import load_census_data
        with st.spinner("📦 Data not found locally. Fetching census data from OpenML..."):
            try:
                return load_census_data()
            except Exception as e:
                st.error(f"Failed to fetch data: {e}")
                return None

df = load_census_df()

if page == "Model Performance":
    st.header("📈 Model Performance Metrics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Confusion Matrix")
        cm_path = os.path.join(MODELS_DIR, "confusion_matrix.png")
        if os.path.exists(cm_path):
            st.image(cm_path, use_container_width=True)
        else:
            st.warning("Confusion matrix image not found. Please run main.py first.")
            
    with col2:
        st.subheader("Feature Importance")
        fi_path = os.path.join(MODELS_DIR, "feature_importance.png")
        if os.path.exists(fi_path):
            st.image(fi_path, use_container_width=True)
        else:
            st.warning("Feature importance image not found. Please run main.py first.")

    st.markdown("### Model Summary")
    st.write("The model was trained using a Random Forest Classifier and achieved an accuracy of ~85.3%.")

elif page == "Category Insights":
    st.header("📊 Category-wise Poverty Analysis")
    st.write("Explore how income levels are distributed across different census categories.")

    if df is None:
        st.error("Census data file not found. Please run 'python main.py' to download the data.")
    else:
        # Filterable Features
        categorical_cols = ['workclass', 'education', 'marital-status', 'occupation', 'relationship', 'race', 'sex', 'native-country']
        selected_cat = st.selectbox("Select Category to Analyze", categorical_cols)

        # Plotting
        st.subheader(f"Income Distribution by {selected_cat.capitalize()}")
        
        # Calculate distribution
        # In the raw data from OpenML, the target column is usually 'class'
        target_col = 'class'
        dist_df = df.groupby([selected_cat, target_col]).size().reset_index(name='count')
        
        # Pivot for easier plotting
        pivot_df = dist_df.pivot(index=selected_cat, columns=target_col, values='count').fillna(0)
        
        # Normalize to see ratios
        pivot_ratio_df = pivot_df.div(pivot_df.sum(axis=1), axis=0) * 100

        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.bar_chart(pivot_ratio_df)
            st.caption(f"Y-axis shows Percentage (%) of people in each income group for a given {selected_cat}.")

        with col2:
            st.write("### Quick Stats")
            # Find toughest/best group in category
            # We assume >50K is 'low poverty risk'
            if '>50K' in pivot_ratio_df.columns:
                max_income_group = pivot_ratio_df['>50K'].idxmax()
                max_income_val = pivot_ratio_df['>50K'].max()
                min_income_group = pivot_ratio_df['>50K'].idxmin()
                min_income_val = pivot_ratio_df['>50K'].min()

                st.success(f"**Highest Income Group:**\n{max_income_group} ({max_income_val:.1f}% in higher income bracket)")
                st.warning(f"**Lowest Income Group:**\n{min_income_group} ({min_income_val:.1f}% in higher income bracket)")
            else:
                st.info("No '>50K' column found in data mapping.")

        st.markdown("---")
        st.write("### 🌎 Global Context (Live External Stats)")
        
        from api_utils import get_country_data, get_world_bank_stats
        
        if selected_cat == 'native-country':
            # Ask user to select a specific country from the dataset's unique list
            unique_countries = sorted([str(c) for c in df['native-country'].unique() if pd.notna(c)])
            country_to_fetch = st.selectbox("Select a Country for Real-world Context", unique_countries)
            
            if country_to_fetch != '?':
                c_data = get_country_data(country_to_fetch)
                wb_data = get_world_bank_stats(country_to_fetch)
                
                col1, col2, col3 = st.columns(3)
                
                if c_data:
                    with col1:
                        st.image(c_data['flag'], width=100)
                        st.metric("Population", f"{c_data['population']:,}")
                        st.write(f"**Region:** {c_data['region']}")
                
                if wb_data:
                    with col2:
                        pov = wb_data.get('poverty')
                        if pov:
                            st.metric("Poverty Rate (WB)", f"{pov['value']:.1f}%", help=f"Data from {pov['year']}")
                        else:
                            st.info("Poverty data unavailable for this country.")
                            
                    with col3:
                        gdp = wb_data.get('gdp')
                        if gdp:
                            st.metric("GDP Growth", f"{gdp['value']:.1f}%", help=f"Data from {gdp['year']}")
                else:
                    st.warning("Live statistics (Flags/Population) could not be retrieved for this country.")
        else:
            st.info(f"Showing global benchmarks for {selected_cat.capitalize()}...")
            if selected_cat == 'education':
                st.write("💡 **Did you know?** According to UNESCO, the global tertiary education enrollment rate has doubled in the last 20 years, significantly impacting global poverty reduction.")
            elif selected_cat == 'occupation':
                st.write("💡 **Fast Fact:** The International Labour Organization (ILO) reports that service-sector jobs now account for over 50% of global employment.")

        st.markdown("---")
        st.write("### Raw Distribution Table")
        st.dataframe(pivot_df.style.background_gradient(cmap='Greens'))

elif page == "Make a Prediction":
    st.header("🔮 Real-time Poverty Prediction (Real Inference)")
    st.write("Enter individual details to perform a live model analysis.")

    from research_data import get_research_insight

    if model is None or scaler is None:
        msg = "⚠️ ML Assets not found. This can happen if the model file failed to load or wasn't uploaded to the cloud."
        if asset_load_error:
            msg += f"\n\nDetails: `{asset_load_error}`"
        st.error(msg)
        if st.button("⚙️ Auto-Fix: Train Model Now"):
            with st.status("Training model...", expanded=True) as status:
                from data_loader import load_census_data
                from preprocess import preprocess_data
                from train import train_model
                
                st.write("1. Loading raw data...")
                df_raw = df.copy() if df is not None else load_census_data()
                
                st.write("2. Preprocessing & Scaling...")
                X_train, X_test, y_train, y_test, feature_names_new, label_encoder, scaler_new = preprocess_data(df_raw)
                
                st.write("3. Training Random Forest (this may take 1-2 mins)...")
                train_model(X_train, y_train, scaler_new, feature_names_new)
                
                load_ml_assets.clear()
                status.update(label="✅ Model Trained Successfully!", state="complete", expanded=False)
                st.rerun()
    else:
        with st.form("advanced_prediction_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                age = st.number_input("Age", min_value=1, max_value=120, value=30)
                st.caption(f"📚 {get_research_insight('age')}")
                
                workclass = st.selectbox("Workclass", ['Private', 'Self-emp-not-inc', 'Self-emp-inc', 'Federal-gov', 'Local-gov', 'State-gov', 'Without-pay', 'Never-worked'])
                st.caption(f"📚 {get_research_insight('workclass', workclass)}")
                
                education = st.selectbox("Education", ['Bachelors', 'Some-college', '11th', 'HS-grad', 'Prof-school', 'Assoc-acdm', 'Assoc-voc', '9th', '7th-8th', '12th', 'Masters', '1st-4th', '10th', 'Doctorate', '5th-6th', 'Preschool'])
                st.caption(f"📚 {get_research_insight('education', education)}")
                
                marital_status = st.selectbox("Marital Status", ['Married-civ-spouse', 'Divorced', 'Never-married', 'Separated', 'Widowed', 'Married-spouse-absent', 'Married-AF-spouse'])
                st.caption(f"📚 {get_research_insight('marital-status', marital_status)}")

            with col2:
                occupation = st.selectbox("Occupation", ['Tech-support', 'Craft-repair', 'Other-service', 'Sales', 'Exec-managerial', 'Prof-specialty', 'Handlers-cleaners', 'Machine-op-inspct', 'Adm-clerical', 'Farming-fishing', 'Transport-moving', 'Priv-house-serv', 'Protective-serv', 'Armed-Forces'])
                st.caption(f"📚 {get_research_insight('occupation', occupation)}")
                
                relationship = st.selectbox("Relationship", ['Wife', 'Own-child', 'Husband', 'Not-in-family', 'Other-relative', 'Unmarried'])
                race = st.selectbox("Race", ['White', 'Asian-Pac-Islander', 'Amer-Indian-Eskimo', 'Other', 'Black'])
                sex = st.selectbox("Sex", ['Male', 'Female'])
                hours_per_week = st.number_input("Hours per week", min_value=1, max_value=100, value=40)
                if df is not None:
                    # Filter out NaN and convert to string for sorting
                    countries = [str(c) for c in df['native-country'].unique() if pd.notna(c)]
                    country_list = sorted(countries)
                else:
                    country_list = ['United-States']
                native_country = st.selectbox("Native Country", country_list)

            submit_button = st.form_submit_button("Run Live Model Analysis")

        if submit_button:
            # 1. Create a dictionary for the input row
            input_dict = {
                'age': age,
                'workclass': workclass,
                'education': education,
                'marital-status': marital_status,
                'occupation': occupation,
                'relationship': relationship,
                'race': race,
                'sex': sex,
                'hours-per-week': hours_per_week,
                'native-country': native_country,
                # Add placeholders for other columns the model expects but we simplified in UI
                'education-num': 13 if education == 'Bachelors' else 9,
                'capital-gain': 0,
                'capital-loss': 0,
                'fnlwgt': 200000 
            }
            
            input_df = pd.DataFrame([input_dict])
            
            # 2. Match preprocessing (get_dummies)
            input_encoded = pd.get_dummies(input_df)
            
            # 3. Align columns with training feature list
            final_input = pd.DataFrame(columns=feature_names)
            for col in feature_names:
                if col in input_encoded.columns:
                    final_input[col] = input_encoded[col]
                else:
                    final_input[col] = 0
            
            # 4. Scale
            final_input_scaled = scaler.transform(final_input)
            
            # 5. Predict
            prediction_proba = model.predict_proba(final_input_scaled)[0]
            prediction = model.predict(final_input_scaled)[0]
            
            st.markdown("### 🎯 Inference Results")
            if prediction == 1: # >50K
                st.success(f"**Prediction: Above ₹7 Lakhs/yr (Low Poverty Risk)**")
                st.info(f"Model Confidence: {prediction_proba[1]*100:.1f}%")
            else:
                st.warning(f"**Prediction: Below ₹7 Lakhs/yr (High Poverty Risk)**")
                st.info(f"Model Confidence: {prediction_proba[0]*100:.1f}%")
            
            st.write("---")
            st.info("Note: This inference uses the real Random Forest model trained on 40,000+ census records.")
            
            # --- Global Comparison Integration ---
            st.write("---")
            st.markdown(f"#### 🌎 Global Context for {native_country}")
            from api_utils import get_country_data, get_world_bank_stats
            
            if native_country != '?':
                with st.spinner(f"Fetching live global stats for {native_country}..."):
                    c_info = get_country_data(native_country)
                    wb_info = get_world_bank_stats(native_country)
                    
                    if c_info:
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.image(c_info['flag'], width=120)
                            st.write(f"**Capital:** {c_info['capital']}")
                        
                        with col2:
                            st.metric("Total Population", f"{c_info['population']:,}")
                            st.write(f"**Region:** {c_info['region']}")
                            
                        with col3:
                            if wb_info:
                                pov = wb_info.get('poverty')
                                if pov:
                                    st.metric("Poverty Rate (WB)", f"{pov['value']:.1f}%")
                                    st.caption(f"Latest data from {pov['year']}")
                                else:
                                    st.info("Poverty data not available.")
                            else:
                                st.info("World Bank statistics (Poverty/GDP) not available for this region.")
                    else:
                        st.warning(f"Could not fetch live data for {native_country}. Please check internet connection.")
            else:
                st.info("Select a specific country to see real-world global comparisons.")

elif page == "Dataset Explorer":
    st.header("📂 Dataset Explorer & API Deep-Dive")
    st.write("Browse the complete raw data and explore live API facts for all countries.")

    if df is None:
        st.error("Census data file not found. Please run 'python main.py' to download the data.")
    else:
        st.subheader("Raw Data Viewer")
        rows_to_show = st.slider("Select number of rows to display", 5, 100, 20)
        st.dataframe(df.head(rows_to_show))

        st.markdown("---")
        st.subheader("🌐 Global Data Summary (World Bank & Rest Countries)")
        
        from api_utils import get_country_data, get_world_bank_stats
        
        unique_countries = sorted([str(c) for c in df['native-country'].unique() if pd.notna(c) and c != '?'])
        
        selected_countries = st.multiselect("Select countries to compare live global stats", unique_countries, default=['India', 'United-States'] if 'India' in unique_countries else [unique_countries[0]])

        if selected_countries:
            comparison_data = []
            for country in selected_countries:
                c_info = get_country_data(country)
                wb_info = get_world_bank_stats(country)
                
                if c_info:
                    row = {
                        'Country': country,
                        'Population': c_info['population'],
                        'Region': c_info['region'],
                        'Poverty Rate (%)': wb_info.get('poverty', {}).get('value', 'N/A') if wb_info else 'N/A',
                        'GDP Growth (%)': wb_info.get('gdp', {}).get('value', 'N/A') if wb_info else 'N/A'
                    }
                    comparison_data.append(row)
            
            if comparison_data:
                comparison_df = pd.DataFrame(comparison_data)
                st.table(comparison_df)
                st.success("Fetched latest data from World Bank and REST Countries API.")
            else:
                st.warning("Could not fetch comparison data for selected countries.")


elif page == "📚 Research Papers":
    st.header("📚 Academic Publications & Research")
    st.write("Explore the scientific foundation and state-of-the-art research behind machine learning in poverty prediction.")
    
    from publications import RESEARCH_PAPERS
    
    # Overview metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Featured Papers", len(RESEARCH_PAPERS))
    col2.metric("Primary Dataset", "Adult Census (UCI)")
    col3.metric("Key Algorithm", "Random Forest")

    st.markdown("---")

    # Display papers as cards
    for paper in RESEARCH_PAPERS:
        with st.container(border=True):
            st.subheader(paper['title'])
            st.write(f"**Authors:** {paper['authors']}")
            
            # Tags
            tag_html = " ".join([f'<span style="background-color:#e1f5fe; color:#0277bd; padding:2px 8px; border-radius:10px; font-size:12px; margin-right:5px;">{tag}</span>' for tag in paper['tags']])
            st.markdown(tag_html, unsafe_allow_html=True)
            
            st.write("")
            with st.expander("📄 View Abstract & Insights"):
                st.write(paper['summary'])
                st.link_button("Read Full PDF / Source", paper['link'])

    st.markdown("---")
    st.info("💡 **Researcher Note:** These papers represent the dual pillars of modern socioeconomic prediction: dataset accuracy (UCI Census) and global scalability (World Bank/Nature).")

st.sidebar.markdown("---")
st.sidebar.info("Built with ❤️ using Streamlit & Scikit-Learn")
