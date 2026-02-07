# Dashboard Deployment Guide

You requested a **shareable link** for your app. The easiest way to get a public link is to use **Streamlit Community Cloud** (Free).

## ⚠️ Important Security Warning
Your application relies on local Excel files (`master.xlsx`, etc.). 
To run this on the cloud, **these files must be uploaded to the repository**. 
> **If your data is sensitive, please create a PRIVATE GitHub repository.**

## Step 1: Prepare Files (Already Done)
I have already created the necessary `requirements.txt` for you.
Ensure your folder contains:
- `app.py` (Main Application)
- `data_loader.py` (Logic)
- `requirements.txt` (Dependencies)
- `master.xlsx` (Data)
- `stock_2512.xlsx` (Data)
- `procurement.xlsx` (Data)

## Step 2: Push to GitHub
1.  Log in to [GitHub](https://github.com).
2.  Create a **New Repository** (Recommended: **Private**).
3.  Upload all the files listed above to this repository.

## Step 3: Deploy on Streamlit Cloud
1.  Go to [Streamlit Community Cloud](https://share.streamlit.io/).
2.  Click **"New app"**.
3.  Select your GitHub repository (`YourName/RepoName`).
4.  **Main file path**: Enter `app.py`.
5.  Click **"Deploy!"**.

## Step 4: Get Your Link
Once deployment finishes (takes ~2-3 mins), you will get a URL like:
`https://your-app-name.streamlit.app`

You can share this link with your team.
