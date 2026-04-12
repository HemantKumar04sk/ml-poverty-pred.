ML Assets not found. Please run 'python main.py' to train the model and generate preprocessors.

# Deployment Guide - Poverty Prediction Dashboard

This guide explains how to deploy your ML project to both **Streamlit Community Cloud** and a **Local/Remote Terminal**.

## 1. Streamlit Community Cloud (Recommended)
This is the easiest way to share your app online for free.

### Steps:
1.  **GitHub Upload**:
    - Initialize a Git repo: `git init`
    - Add files: `git add .` (Wait! Ensure `models/` is included but `venv/` is ignored).
    - Commit and Push to a GitHub repository.
2.  **Connect to Streamlit**:
    - Go to [share.streamlit.io](https://share.streamlit.io/).
    - Connect your GitHub account.
    - Select your repository, branch, and main file (`dashboard.py`).
3.  **Deployment**:
    - Click **Deploy**.
    - **Self-Healing**: The app is configured to automatically download the Census data from OpenML if it's missing on the cloud server.

> [!TIP]
> Make sure your `requirements.txt` is updated so Streamlit knows which libraries to install.

---

## 2. Terminal Deployment (Local or VPS)
Use this if you want to run the app on your own computer or a private server.

### Steps:
1.  **Clone/Copy**: Move your project folder to the target machine.
2.  **Environment Setup**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # Windows
    source venv/bin/activate # Linux/Mac
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Data & Model Generation**:
    If you haven't copied the `data/` and `models/` folders, run:
    ```bash
    python main.py
    ```
5.  **Run Dashboard**:
    ```bash
    streamlit run dashboard.py
    ```

---

## 🛠️ Troubleshooting
- **Missing Data Error**: If you see "Census data file not found", the app will now try to download it automatically. Ensure the server has internet access.
- **Model Loading Error**: Ensure the `.joblib` files in the `models/` directory were uploaded to your server/GitHub.
- **Port Access**: If running on a VPS, ensure port `8501` is open in your firewall.
