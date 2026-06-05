# 🧠 Mindlet: Behavior-Aware AI Productivity Operating System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React Native](https://img.shields.io/badge/Frontend-React_Native-61DAFB.svg?style=flat&logo=react&logoColor=black)](https://reactnative.dev/)
[![PyTorch](https://img.shields.io/badge/ML-PyTorch-EE4C2C.svg?style=flat&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![MongoDB](https://img.shields.io/badge/Database-MongoDB-47A248.svg?style=flat&logo=mongodb&logoColor=white)](https://www.mongodb.com/)

**Mindlet** is a behavior-aware AI-powered productivity platform designed to detect and proactively prevent user distraction on smartphones in real time. 

Unlike traditional productivity tools that block apps reactively after distraction has occurred, Mindlet leverages a **machine learning model trained on temporal behavioral features** to evaluate attention drift and predict distraction risk *before* it happens. When a high risk of distraction is detected, Mindlet triggers context-aware, AI-generated cognitive interventions to help users rebuild focus.

---

## 🗺️ System Architecture

Mindlet follows a **Client → Intelligence Layer → Data Layer** architecture.

```mermaid
graph TD
    subgraph Client [Mobile Application Layer - React Native]
        A["Usage Monitoring Engine (Android UsageStatsManager)"] --> B["Sliding Behavior Window (5-Minute Buffer)"]
        B --> C["Feature Packet Generator"]
    end

    subgraph Intelligence [Backend Intelligence Layer - FastAPI]
        C -->|HTTP POST every 60s| D["FastAPI Intelligence Hub"]
        D --> E["ML Distraction Prediction Engine (RandomForest)"]
        D --> F["LLM Intervention Engine (Groq / Llama-3)"]
        E -->|Prediction & Probabilities| D
        F -->|Cognitive Reset Challenges| D
    end

    subgraph Storage [Data Layer - MongoDB]
        D -->|Write/Read Logs & User State| G[("MongoDB Database")]
    end

    D -->|Push Notification / Overlay Challenge| A
```

---

## ⚡ Core Features

### 1. Sliding Window Behavior Analysis
Instead of analyzing isolated events, Mindlet evaluates smartphone usage patterns within a rolling **5-minute sliding window**. This allows the prediction model to recognize early signatures of attention drift, such as:
*   Rapid switching between applications.
*   Sudden spikes in notification receipts.
*   Repetitive device unlocking (compulsive checking).
*   Abrupt transitions from productive applications to social media.

### 2. Temporal Feature Engineering
Every **60 seconds**, the mobile client aggregates the usage metadata into a structured feature vector and transmits it to the backend.

| Feature Name | Type | Description |
| :--- | :--- | :--- |
| `hour_of_day` | Integer | Hour of the day (0–23) to capture diurnal behavior patterns |
| `day_of_week` | Integer | Day of the week (0–6) to distinguish weekday vs. weekend patterns |
| `social_usage_last_5min` | Float | Cumulative duration (seconds) spent on social media in the last 5 min |
| `social_ratio` | Float | Ratio of social media time to total active screen time |
| `app_switch_rate` | Integer | Total number of application switches within the window |
| `notification_spike` | Integer | Sudden increase in notifications |
| `unlock_count` | Integer | Frequency of device unlock events |
| `avg_session_last_5min` | Float | Average duration of an active app session |
| `focus_trend` | Float | Metric indicating whether user focus is improving or degrading |

### 3. Machine Learning Prediction Engine
The backend integrates a **RandomForest classifier** trained on temporal behavioral features to output:
*   **Prediction**: `0` (Productive) or `1` (Distraction Risk).
*   **Probability**: Confidence score (e.g., `0.82` or 82% risk of distraction).

The model is serialized at: `backend/ml_models/distraction_model_temporal.pt`.

### 4. AI-Powered Cognitive Interventions
When the predicted distraction risk exceeds a predefined threshold, the system triggers the **Intervention Engine**:
*   Uses the **Groq API** running **Llama-3** to generate context-aware cognitive tasks.
*   **Intervention Types**:
    *   *Knowledge Challenges*: Quick quizzes (e.g., programming/SQL questions).
    *   *Micro-learning tasks*: Brief articles or definitions.
    *   *Breathing & Mindfulness Resets*: Guided breathing cycles.
    *   *Coding/Logic Puzzles*: Rapid-fire exercises to activate executive functions.

### 5. Gamification & Task Validation
*   **Task Validation**: Prevents spoofing by verifying behavior post-intervention (e.g., verifying that the foreground application remains in the productivity category for a required period).
*   **Progression System**: Users earn **XP**, maintain **Focus Streaks**, and level up as they successfully complete interventions and hit focus goals.

---

## 📁 Project Structure

```text
Mindleet/
├── backend/                             # FastAPI Python Backend
│   ├── main.py                          # Server entry point
│   ├── security.py                      # JWT & encryption utilities
│   ├── routes/                          # API route handlers
│   │   ├── auth.py                      # User authentication
│   │   ├── predict_distraction.py       # ML telemetry endpoint
│   │   ├── interventions.py             # Groq LLM prompt & task dispatcher
│   │   ├── tasks.py                     # Focus tasks & validation logic
│   │   └── analytics.py                 # Focus trends reports
│   ├── ml_engine/                       # Model training & inference logic
│   │   ├── predictor.py                 # PyTorch model wrappers
│   │   └── train_model.py               # Model training script
│   ├── ml_models/                       # Trained model weights
│   │   └── distraction_model_temporal.pt
│   ├── database/                        # Database connector
│   │   └── mongodb.py                   # MongoDB interaction methods
│   ├── schemas/                         # Pydantic schemas
│   │   └── feature_packet.py            # Telemetry structures
│   └── requirements.txt                 # Backend Python dependencies
│
├── mobile_app/                          # React Native Mobile App
│   └── react_native_app/
│       ├── components/                  # Shared UI components
│       ├── screens/                     # App screens (Dashboard, Focus, etc.)
│       └── services/                    # API and background task integrations
│
├── RUNNING.md                           # Detailed execution guide
├── SystemArchitecture.md                # In-depth architectural design spec
└── workflow_text.md                     # High-level vision and build prompt
```

---

## 🚀 Quick Start Guide

For full instructions, environment configurations, and troubleshooting, refer to [RUNNING.md](file:///c:/Users/Mihir/Mindlet_Project/RUNNING.md).

### 1. Run the Backend (FastAPI)

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Activate your virtual environment:
   *   **Windows**: `.\.venv\Scripts\Activate.ps1`
   *   **macOS/Linux**: `source .venv/bin/activate`
3. Start the uvicorn development server:
   ```bash
   uvicorn main:app --reload
   ```
4. Access API docs at `http://127.0.0.1:8000/docs`.

> [!NOTE]
> Make sure to configure the `backend/.env` file with your `MONGODB_URL` and `GROQ_API_KEY`.

### 2. Run the Mobile App (React Native)

1. Navigate to the App directory:
   ```bash
   cd mobile_app/react_native_app
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Metro Bundler:
   ```bash
   npm start
   ```
4. Run the app on Android (Emulator or physical device):
   ```bash
   npm run android
   ```

---

## 🔒 Security & Privacy
Mindlet maintains a strict **privacy-first** design:
*   **No keystroke logging** or screen capturing.
*   **App Usage Metadata only**: The system only tracks active package names and durations (e.g., `com.instagram.android`, `180s`).
*   **Fully encrypted** communication over HTTPS and JWT-based authentication.

---

## 🔮 Future Enhancements
*   **Sequence Modeling**: Upgrading the RandomForest model to **LSTM** or **Transformer-based** sequence architectures for more accurate temporal trajectory analysis.
*   **Emotion Sensing**: Integrating subtle biometric/sensor signals to gauge stress or exhaustion.
*   **Reinforcement Learning**: Optimizing intervention choice and timing based on user-specific success rates.
*   **Personalized Habit Models**: Adjusting threshold classifiers dynamically for individual usage patterns.
