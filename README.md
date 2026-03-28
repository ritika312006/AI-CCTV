# 🎥 AI CCTV Monitoring System

## 📌 Overview

This project is an AI-based CCTV monitoring system that detects motion using a laptop camera and captures images automatically when any unusual activity is detected. It also maintains a log of all detected events.

This project is being actively developed and improved as a core AI project.

---

## 🚀 Features

* 📷 Real-time camera monitoring
* ⚡ Motion detection using OpenCV
* 🖼️ Automatic image capture on detection
* 📝 Alert logging system
* 💻 Works on CPU (no GPU required)

---

## 🛠️ Tech Stack

* Python
* OpenCV
* YOLO (Ultralytics)

---

## 📂 Project Structure

AI-CCTV/
│── code.py
│── alerts/ (auto-generated images)
│── alert_log.txt
│── yolov8n.pt

---

## ▶️ How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/ritika312006/AI-CCTV.git
   ```

2. Navigate to the project folder:

   ```bash
   cd AI-CCTV
   ```

3. Install dependencies:

   ```bash
   pip install opencv-python ultralytics
   ```

4. Run the project:

   ```bash
   python code.py
   ```

---

## 📸 Output

* Captured images are stored in the `alerts/` folder
* Logs are saved in `alert_log.txt`

---

## 🎯 Use Cases

* Home security system
* Office surveillance
* Basic AI-based monitoring solution

---

## ⚠️ Current Limitations

* SMS/Email alerts are not implemented yet (requires paid API tokens)
* Model is not trained on a custom real-world dataset
* Using a pre-trained lightweight YOLO model
* No GPU support currently (running on CPU only)

---

## 🔮 Future Improvements

* 📩 Add SMS/Email alert system (using APIs like Twilio)
* 🧠 Train model on real-world CCTV datasets for better accuracy
* ⚡ GPU-based optimization for real-time performance
* 🌐 Build a web dashboard (Streamlit)
* 👤 Add face recognition and suspicious activity detection

---

## 💡 Project Status

🚧 This project is currently under development and will be continuously improved.
Future versions will include real dataset training, alert systems, and advanced AI features.

---

## 👩‍💻 Author

Ritika Bagoria
B.Tech AI & Data Science
AI/ML Developer | Aspiring Data Scientist
