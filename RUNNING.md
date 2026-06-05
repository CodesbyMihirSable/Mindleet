# Mindlet Project - Running Documentation

This document provides instructions on how to start both the backend and the frontend for the Mindlet Project.

## 1. Backend (FastAPI)

The backend is built using Python and FastAPI, and connects to MongoDB.

### Prerequisites
- Python 3
- MongoDB (configured via `.env` file)

### Steps to Run
1. Open a terminal and navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Activate the virtual environment:
   - On Windows: `.\.venv\Scripts\Activate.ps1`
   - On Mac/Linux: `source .venv/bin/activate`
3. Run the backend server using `uvicorn`:
   ```bash
   uvicorn main:app --reload
   ```
4. The API will be available at `http://127.0.0.1:8000`. You can view the interactive API documentation at `http://127.0.0.1:8000/docs`.

---

## 2. Frontend (React Native Mobile App)

The frontend is a React Native mobile application located in `mobile_app/react_native_app`.

### Prerequisites
- Node.js (v22+)
- React Native CLI
- Android Studio with an Android Emulator or a physical device connected via USB debugging.

### Steps to Run
1. Open a terminal and navigate to the React Native app directory:
   ```bash
   cd mobile_app/react_native_app
   ```
2. Install dependencies (if not already installed):
   ```bash
   npm install
   ```
3. Start the Metro Bundler:
   ```bash
   npm start
   ```
4. In a **new terminal window** (also inside `mobile_app/react_native_app`), run the app on your Android emulator or connected device:
   ```bash
   npm run android
   ```
   *(Alternatively, you can press `a` in the terminal where the Metro bundler is running to launch it on Android).*

---

## Troubleshooting
- **GROQ API Key Error**: If the backend fails to start due to a missing API key, ensure your `.env` file in the `backend` directory has `GROQ_API_KEY` properly configured.
- **Metro Bundler Cache Issues**: If you face issues with React Native, you can start Metro with a cleared cache using `npm start -- --reset-cache`.
- **MongoDB Connection**: Make sure MongoDB is accessible at the `MONGODB_URL` specified in `backend/.env`.
- **`adb` is not recognized error**: If `npm run android` fails with `'adb' is not recognized as an internal or external command`, you need to add the Android platform-tools to your system's PATH. 
  - Add `%LOCALAPPDATA%\Android\Sdk\platform-tools` to your system Environment Variables under `Path`.
  - To verify your device is connected for USB debugging, run `adb devices` in your terminal. You should see your device listed as `device`.
- **"Unable to load script" on Physical Device**: If your app launches but shows a red screen with "Unable to load script", you need to forward the Metro bundler port to your device over USB. Run this in your terminal: `adb reverse tcp:8081 tcp:8081`, then tap "Reload" in the app.
- **"Network Error" when calling Backend API on Physical Device**: If the app fails to fetch data from the backend (e.g., `AxiosError: Network Error`), you need to forward the backend port over USB. Run this in your terminal: `adb reverse tcp:8000 tcp:8000`.
