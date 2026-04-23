# PROJECT REPORT
# CENSUS POVERTY PREDICTION AND SOCIO-ECONOMIC ANALYSIS SYSTEM

**Submitted in partial fulfillment of the requirements for the degree of**
**[DEGREE NAME - e.g., Bachelor of Technology]**
**in**
**[DEPARTMENT NAME - e.g., Computer Science and Engineering]**

**By**
**[YOUR NAME HERE]**
**[ROLL NO / ENROLLMENT ID]**

**Under the Guidance of**
**[SUPERVISOR NAME HERE]**
**[DESIGNATION]**

---

## CERTIFICATE

This is to certify that the project entitled **"Census Poverty Prediction and Socio-Economic Analysis System"** is a bona fide work carried out by **[YOUR NAME HERE]** in partial fulfillment of the requirements for the degree of **[DEGREE NAME]** during the academic year **2025-2026**.

The results embodied in this report have been verified and are found to be satisfactory.

\
\
**[SUPERVISOR NAME]** \
(Project Guide)

\
\
**[HOD NAME]** \
(Head of Department)

---

## ACKNOWLEDGMENT

I would like to express my deep sense of gratitude to my project guide, **[SUPERVISOR NAME]**, for their constant encouragement and valuable suggestions during the course of this project.

I am also thankful to the Department of **[DEPARTMENT NAME]** at **[COLLEGE NAME]** for providing the necessary facilities and a conducive environment for the successful completion of this work.

Finally, I would like to thank my family and friends for their continuous support and motivation.

**[YOUR NAME HERE]**

---

## ABSTRACT

This project presents a robust Machine Learning framework for predicting income levels based on demographic and employment attributes, serving as a proxy for poverty risk analysis. Urbanization and economic shifts have made it critical to identify vulnerable populations for targeted social welfare. Using the **Adult Census Income** dataset (OpenML ID: 1590), which includes 48,842 instances and 14 socio-economic features, we implemented a **Random Forest Classifier**.

The system achieves an accuracy of **~85.3%**. A key feature of this work is the integration of an interactive **Streamlit Dashboard** that provides real-time inference, category-wise visual insights, and live global economic context by fetching data from the **World Bank** and **REST Countries APIs**. The project demonstrates the effectiveness of ensemble learning in socio-economic forecasting and provides a tool for data-driven decision-making.

---

## TABLE OF CONTENTS

1.  **Introduction**
    1.1 Overview
    1.2 Problem Statement
    1.3 Objectives
2.  **Literature Survey**
    2.1 Socio-economic Data Analysis
    2.2 Machine Learning in Poverty Prediction
3.  **System Requirements**
    3.1 Hardware Requirements
    3.2 Software Requirements
4.  **Proposed Methodology**
    4.1 Dataset Description
    4.2 Data Preprocessing
    4.3 Model Architecture (Random Forest)
5.  **Implementation & Design**
    5.1 Backend Pipeline
    5.2 Frontend Dashboard
    5.3 External API Integrations
6.  **Results & Evaluation**
    6.1 Performance Metrics
    6.2 Feature Importance Analysis
    6.3 Screenshot of Interface
7.  **Conclusion & Future Scope**
8.  **References**

---

## CHAPTER 1: INTRODUCTION

### 1.1 Overview
Poverty is a complex, multi-dimensional issue. Traditionally, identifying the poor relied on periodic surveys which are expensive and time-consuming. Modern data science offers an alternative by using census data to predict household economic status.

### 1.2 Problem Statement
To design and develop a machine learning system that can accurately predict whether an individual's income exceeds $50,000/year based on census parameters, and to provide a visual interface for deeper sociological analysis.

### 1.3 Objectives
-   To preprocess raw census data for machine learning compatibility.
-   To train a Random Forest model with high predictive accuracy.
-   To build a real-time inference engine.
-   To integrate global economic indicators via External APIs.

---

## CHAPTER 4: PROPOSED METHODOLOGY

### 4.1 Dataset Description
We utilized the **Adult Census Income** dataset from OpenML.
-   **Features**: Age, Workclass, Education, Marital Status, Occupation, Relationship, Race, Sex, Capital Gain, Capital Loss, Hours per week, Native Country.
-   **Target**: Income Class (>50K or <=50K).

### 4.2 Data Preprocessing
-   **Handling Missing Data**: Removed instances with '?' values.
-   **Encoding**: Applied Label Encoding for the target and One-Hot Encoding for categorical features.
-   **Scaling**: Used `StandardScaler` on continuous variables like age and hours-per-week.

### 4.3 Random Forest Algorithm
Random Forest is an ensemble learning method that constructs a multitude of decision trees. It reduces variance by averaging the results of multiple trees, making it ideal for the diverse features found in census data.

---

## CHAPTER 6: RESULTS & EVALUATION

### 6.1 Performance
The model achieved an **Accuracy of ~85.3%**.
The classification report indicates strong precision and recall for the majority class, with competitive performance for the high-income minority class.

### 6.2 Feature Importance
Education (specifically `education-num`), Age, and Capital Gain were identified as the most significant features influencing the prediction.

---

## CHAPTER 7: CONCLUSION & FUTURE SCOPE

The project successfully automates the classification of economic status using census data. The integration of live APIs provides a unique global context that distinguishes this system from standard ML pipelines.

**Future Scope**:
-   Implementing Deep Neural Networks (MLP) for improved accuracy.
-   Integrating real-time local survey data via mobile apps.
-   Expanding the scope to multi-class poverty levels (Extremely Poor, Poor, Middle Class).

---

## REFERENCES
1.  UCI Machine Learning Repository: Adult Census Income Dataset.
2.  Scikit-Learn Documentation: Ensemble Methods (Random Forest).
3.  World Bank Data API for Global Poverty Headcount Ratio.
4.  Streamlit Framework for interactive Data Apps.
