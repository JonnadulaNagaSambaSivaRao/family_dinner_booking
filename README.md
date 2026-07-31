# 🍽️ Restaurant Booking System using LangGraph & Groq AI

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-Workflow-success?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLM-orange?style=for-the-badge)
![Graphviz](https://img.shields.io/badge/Graph-Visualization-red?style=for-the-badge)

</p>

---

# 📖 Project Overview

This project demonstrates a **Restaurant Booking System** built using **LangGraph**, **LangChain**, and **Groq LLM**.

The workflow accepts booking details from the customer, checks table availability based on the number of family members, and automatically generates a professional booking confirmation using an AI model.

A workflow diagram is also generated as an image.

---

# ✨ Features

✅ Restaurant booking workflow using LangGraph

✅ AI-generated booking confirmation using Groq LLM

✅ Conditional flow based on table availability

✅ Mermaid flowchart exported as PNG

✅ Interactive terminal application

✅ Simple and beginner-friendly code

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| 🐍 Python | Programming Language |
| 🔗 LangGraph | Workflow Orchestration |
| 🧠 LangChain | Prompt Management |
| ⚡ Groq | Large Language Model |
| 🌱 Python Dotenv | Environment Variables |
| 📊 Graphviz | Flowchart Generation |

---

# 📂 Project Structure

```
Restaurant-Booking-System/
│
├── main.py
├── .env
├── restaurant_booking_flow.png
├── README.md
└── requirements.txt
```

---

# 🔄 Workflow

```
START
   │
   ▼
Receive Booking Request
   │
   ▼
Check Table Availability
   │
   ├──────────────┐
   │              │
Available      Not Available
   │              │
   ▼              ▼
Confirm        End
Booking
   │
   ▼
Generate AI Confirmation
   │
   ▼
END
```

---

# 📸 Workflow Image

After running the program, the following image is generated automatically.

```
restaurant_booking_flow.png
```

---

# 🚀 Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/Restaurant-Booking-System.git
```

```bash
cd Restaurant-Booking-System
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install langgraph langchain langchain-groq python-dotenv graphviz
```

---

## 4️⃣ Configure Environment Variables

Create a **.env** file.

```env
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Run Project

```bash
python main.py
```

---

# 💻 Sample Input

```
Customer Name:
John

Number of Family Members:
4

Booking Date:
25-08-2026

Booking Time:
7:30 PM
```

---

# 📤 Sample Output

```
Booking Request Received

Checking Table Availability...

Booking Confirmed

------ Booking Confirmation ------

Dear John,

Your table has been successfully booked.

Booking Details:

• Family Members: 4

• Date: 25-08-2026

• Time: 7:30 PM

We look forward to serving you.

Best Regards,
Restaurant Team
```

---

# ❌ If Table is Not Available

Example

```
Customer Name:
John

Family Members:
12
```

Output

```
Booking Request Received

Checking Table Availability...

Final Status:
Table Not Available

Sorry!
No table is available for the requested family size.
```

---

# 🧠 LangGraph Workflow

```
START
   │
   ▼
Receive Booking
   │
   ▼
Availability Check
   │
   ├──────────────┐
   │              │
Available     Not Available
   │              │
   ▼              ▼
Confirmation    END
   │
   ▼
END
```

---

# 📦 Python Packages

- langgraph
- langchain
- langchain-groq
- python-dotenv
- graphviz

---

# 🎯 Learning Objectives

- Learn LangGraph workflows
- Understand conditional nodes
- Integrate Groq LLM with LangChain
- Build AI-powered automation
- Generate workflow diagrams
- Handle state using TypedDict

---

# 👨‍💻 Author

**Jonnadula Naga Samba Siva Rao**

Python Developer | AI Enthusiast | LangGraph Learner

---

# ⭐ If you like this project

Give this repository a ⭐ on GitHub.

Happy Coding! 🚀
