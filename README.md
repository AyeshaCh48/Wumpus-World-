# 🧠 Wumpus World AI (Flask + Knowledge-Based Agent)

An interactive **Wumpus World simulation** built using **Flask (backend)** and **HTML/CSS/JavaScript (frontend)** that demonstrates how a **knowledge-based AI agent performs logical inference** in an uncertain environment.

---

## 🚀 Features

- 🎮 Interactive grid-based game
- 🤖 Knowledge-Based Agent (KB reasoning)
- 🧠 Logical inference using facts (`-P`, `-W`)
- 🌫️ Percepts system:
  - Breeze → Pit nearby
  - Stench → Wumpus nearby
- ⚠️ Random hazard generation (15% pits)
- 📊 Real-time dashboard:
  - Percepts
  - Inference steps
  - Safe inferred cells
- 🎨 Cyberpunk-themed UI

---

## 🧩 Problem Concept

This project implements the classic **Wumpus World problem** from Artificial Intelligence.

### Environment includes:
- 🕳️ Pits → create Breeze
- 👹 Wumpus → creates Stench
- 🤖 Agent → starts at (0,0)
- 🟩 Safe cells inferred through logic

---

## 🧠 AI Logic & Knowledge Base

The system uses a **Knowledge Base (KB)** to store facts:

- `-P_x_y` → No pit at (x,y)
- `-W_x_y` → No Wumpus at (x,y)

### Inference Rules:
- No Breeze → Adjacent cells have NO pits
- No Stench → Adjacent cells have NO Wumpus

### Safety Check:
A cell is considered safe only if:-P_x_y AND -W_x_y

---

## ⚙️ Backend (Flask)

### API Endpoints

#### `POST /api/start`
Initializes game:
- Grid size
- Random pits (15%)
- Random Wumpus
- Initializes KB

#### `POST /api/move`
- Moves agent
- Updates KB
- Checks hazards
- Performs inference

---

## 🖥️ Frontend

- Dynamic grid rendering
- Click-to-move agent
- Real-time updates via Fetch API
- Color-coded cells:
  - 🟢 Visited (Safe)
  - ⚫ Unknown
  - 🟩 Inferred Safe
  - 🔴 Hazard (after game over)

---

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Logic:** Knowledge-Based AI (Inference)

---

## 📦 Installation & Run

```bash
# Clone repository
git clone https://github.com/your-username/wumpus-world-flask.git

# Navigate into project
cd wumpus-world-flask

# Install Flask
pip install flask

# Run the app
python app.py
