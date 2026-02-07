# Firebase Deployment Plan - Streamlit via st-lite

The goal is to deploy the current Streamlit application to Firebase. Since standard Firebase Hosting is static and we want to avoid complex Cloud Run/Docker setups (which lack local tool support), we will use **st-lite**. This runs the Streamlit app entirely in the user's browser using WebAssembly (Pyodide), served via reliable Firebase Hosting.

## User Review Required

> [!IMPORTANT]
> **Authentication**: You will need to run `firebase login` to authenticate the CLI.
> **Performance**: The app loads ~8MB of Excel data into the browser memory. Initial load might take a few seconds.

## Proposed Changes

We will create a `public` directory to serve as the distribution folder.

### 1. Build Structure
We will create a `public/` folder and copy the necessary application files into it:
- `app.py`
- `data_loader.py`
- `requirements.txt`
- `*.xlsx` (Data files)

### 2. Configuration Files

#### [NEW] `public/index.html`
- A wrapper HTML file that loads the `st-lite` library (WASM).
- Mounts the local files into the in-browser virtual filesystem.
- Installs dependencies (`pandas`, `plotly`, `openpyxl`).

#### [NEW] `firebase.json`
- Configures Firebase Hosting to serve the `public/` directory.

#### [NEW] `.firebaserc`
- Sets the default project alias.

## Verification Plan

### Manual Verification
1.  Run `firebase deploy`.
2.  Open the hosted URL.
3.  Verify the app loads (it will show a "Booting..." screen initially) and interacts with the data correctly.
