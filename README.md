**MindLet: A Human-Centered AI System for Adaptive Digital Well-Being and Productive Habit Formation**
📖 Overview
MindLet is a Human-Centered AI-powered Digital Well-Being System designed to help users reduce digital distractions, improve focus, and build productive habits.
Unlike traditional screen-time monitoring applications that rely on app blocking and usage restrictions, MindLet analyzes smartphone behavioral patterns, predicts distraction using Machine Learning, and generates personalized productivity interventions through AI.
The system transforms moments of distraction into opportunities for productive engagement by providing adaptive micro-tasks, focus challenges, and gamified feedback mechanisms.

🎯 Problem Statement
Modern digital environments are filled with distractions such as:
Social media platforms
Notifications
Entertainment applications
Continuous context switching

Existing digital well-being tools primarily focus on:
Screen time monitoring
App blocking
Generic reminders

These approaches are often reactive, non-personalized, and ineffective for long-term behavioral improvement.

MindLet addresses this challenge by using Artificial Intelligence and Machine Learning to detect distraction patterns and guide users toward productive behavior.

✨ Key Features
📱 Behavioral Monitoring
Foreground app usage tracking
Session duration analysis
App switching detection
Notification activity monitoring
Device unlock tracking

🧠 Distraction Prediction
Behavioral feature extraction
Random Forest based prediction
Real-time distraction detection
Attention drift analysis

🤖 AI-Powered Task Generation
Personalized productivity tasks
Goal-oriented interventions
User profile-based recommendations
Adaptive task generation using LLMs

🎮 Gamification
Experience Points (XP)
Productivity Streaks
Focus Time Tracking
Task Completion Rewards

👤 Personalized User Profiling
Onboarding questionnaire
Goal identification
Productivity preferences
Role-based customization

💬 AI Coach
Conversational productivity assistant
Personalized guidance
Context-aware recommendations

🏗️ System Architecture
React Native Mobile App
            │
            ▼
Behavior Monitoring Module
            │
            ▼
Feature Generation Module
            │
            ▼
FastAPI Backend
            │
      ┌─────┴─────┐
      ▼           ▼
ML Prediction   AI Task Generator
(Random Forest)    (LLM)
      │           │
      └─────┬─────┘
            ▼
       MongoDB
            │
            ▼
User Dashboard & Feedback

⚙️ Technology Stack
**Frontend**
React Native
TypeScript
React Navigation

**Backend**
FastAPI
Python

**Database**
MongoDB

**Machine Learning**
Scikit-Learn
Random Forest Classifier
Pandas
NumPy

**AI Integration**
Groq API
Large Language Models (LLMs)

**Android Services**
UsageStatsManager
Foreground Services
Notification Access APIs

🧠 Machine Learning Pipeline
**Input Behavioral Signals**
App Usage Duration
App Switch Rate
Social Media Ratio
Notification Frequency
Unlock Count
Focus Trend

**Feature Engineering**
Raw Usage Data
        │
        ▼
Behavior Window
        │
        ▼
Feature Extraction
        │
        ▼
Feature Vector

**Prediction**
Feature Vector
        │
        ▼
Random Forest Classifier
        │
        ▼
Productive / Distracted

📂 Project Structure
MindLet/
│
├── frontend/
│   ├── src/
│   ├── screens/
│   ├── components/
│   ├── services/
│   └── assets/
│
├── backend/
│   ├── api/
│   ├── models/
│   ├── services/
│   ├── routes/
│   └── main.py
│
├── ml/
│   ├── dataset/
│   ├── training/
│   ├── models/
│   └── prediction/
│
├── database/
│   └── schemas/
│
├── docs/
│
└── README.md


📊 Core Modules
1. User Profiling Module
Collects:
User role
Productivity goals
Preferred work schedule
Focus preferences
Distraction sources

2. Monitoring Module
Tracks:
App usage
Notifications
Unlock events
Session behavior

3. Prediction Engine
Predicts:
Distraction likelihood
Attention drift

4. Intervention Engine
Generates:
Personalized micro-tasks
Focus challenges
Productivity recommendations

5. Gamification Engine
Manages:
XP
Streaks
Rewards
Progress tracking

📸 Application Screens
User Registration
Onboarding Survey
Dashboard
Daily Tasks
Focus Session Timer
AI Coach
Profile & Progress
Analytics Dashboard

🔮 Future Enhancements
Intelligent Focus Mode
Lock distracting applications during focus sessions
Allow essential applications such as calls and emails
Context-aware app access management

Re-Learning & Task Reminder System
Detect incomplete tasks
Intelligent follow-up reminders
Personalized productivity nudges

Advanced ML Models
Deep Learning
LSTM-based behavior analysis
Personalized user models

Cross-Platform Support
Android
iOS
Desktop Integration

🎓 Academic Information
Project Title:
MindLet: A Human-Centered AI System for Adaptive Digital Well-Being and Productive Habit Formation

Domain:
Artificial Intelligence, Machine Learning, Human-Computer Interaction, Digital Well-Being

Objective:
To create an intelligent system that detects digital distraction and promotes productive behavior through adaptive interventions and personalized guidance.

👨‍💻 Contributors
Mihir Sable
Omkar Gurav
