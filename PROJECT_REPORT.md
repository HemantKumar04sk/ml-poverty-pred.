# Project Report: Census Poverty Prediction & Socio-Economic Analysis

## 1. Abstract
This project implements an end-to-end Machine Learning pipeline to predict poverty levels based on demographic and employment data. Utilizing the **Adult Census Income** dataset, we developed a **Random Forest Classifier** that achieves an accuracy of **~85.3%**. The system is integrated into a dynamic **Streamlit Dashboard** that features real-time inference, global economic context via World Bank APIs, and sociological research insights.

---

## 2. Introduction
Poverty prediction is a critical task for policy-makers and international organizations to allocate resources effectively. This project leverages the "Adult" dataset (often referred to as the Census Income dataset) to classify whether an individual's income exceeds $50,000 per year—a standard proxy for economic stability and poverty risk in standardized census reports.

---

## 3. Dataset Overview
-   **Source**: OpenML (ID: 1590) / UCI Machine Learning Repository.
-   **Size**: 48,842 instances.
-   **Target Variable**: `class` (>50K vs <=50K).
-   **Key Features**:
    -   **Demographic**: Age, Race, Sex, Native Country.
    -   **Professional**: Workclass, Occupation, Hours per Week.
    -   **Educational**: Education Level, Years of Education.
    -   **Social**: Marital Status, Relationship status.

---

## 4. Methodology

### 4.1 Data Preprocessing
To ensure model robustness, the following steps were implemented:
1.  **Missing Value Handling**: Instances with '?' placeholders were identified and removed.
2.  **Target Encoding**: The income classes were encoded into binary values (0 and 1).
3.  **Categorical Encoding**: One-Hot Encoding (via `pd.get_dummies`) was used to transform categorical features like `occupation` and `workclass` into numerical format.
4.  **Feature Scaling**: A `StandardScaler` was applied to numerical features (Age, Hours per week) to ensure uniform weight distribution during training.

### 4.2 Model Selection
We selected the **Random Forest Classifier** due to its:
-   Superior ability to handle non-linear relationships.
-   Built-in feature importance analysis.
-   Robustness against overfitting compared to single decision trees.
-   **Hyperparameters**: 100 estimators, random state 42.

---

## 5. Results & Evaluation

### 5.1 Performance Metrics
The model was evaluated using a 20% hold-out test set.
-   **Overall Accuracy**: ~85.3%
-   **Evaluation Strategy**: We utilized a Confusion Matrix to analyze False Positives and False Negatives, ensuring the model performs reliably across both income classes.

### 5.2 Feature Importance
Analysis revealed that the following factors are the strongest predictors of economic status in the model:
1.  **Age**: Strong correlation with career progression.
2.  **Education-Num**: Higher education levels directly link to higher income brackets.
3.  **Capital Gain**: Significant indicator of wealth accumulation.
4.  **Hours per Week**: Reflects labor intensity and employment type.

---

## 6. System Features

### 6.1 Real-Time Inference
The application provides a "Make a Prediction" interface where users can input individual details. The model processes this input through the saved preprocessing pipeline (`scaler.joblib`) to provide a live prediction with confidence scores.

### 6.2 Global Context Integration
To ground the census data in real-world reality, the system integrates:
-   **REST Countries API**: Displays flags and population stats.
-   **World Bank API**: Fetches live Poverty Rates and GDP Growth figures for the user's selected country.

### 6.3 Research-Driven Insights
The dashboard embeds sociological findings (e.g., "Life-cycle poverty theory") to provide educational context for the user, moving beyond pure data to explain the "why" behind the numbers.

---

## 7. Technology Stack
-   **Languages**: Python 3.x
-   **ML Framework**: Scikit-Learn
-   **Data Processing**: Pandas, NumPy
-   **Visualization**: Matplotlib, Seaborn
-   **Web Dashboard**: Streamlit
-   **Serialization**: Joblib

---

## 8. Conclusion & Future Scope
The project successfully demonstrates how machine learning can be used to interpret census data and provide actionable socio-economic insights. 

**Future Enhancements:**
-   **Deep Learning**: implementing Neural Networks for potentially higher accuracy.
-   **Time-Series Analysis**: Incorporating historical census data to track poverty trends over decades.
-   **Granular Geography**: Integrating sub-national data for more localized poverty mapping.

---
**Report Generated on**: 2026-04-21
**Project Repo**: [Poverty Prediction Dashboard]
