# ☁️ Serverless Cloud Portfolio

A fully serverless portfolio website built and deployed on AWS — featuring a live visitor counter powered by a Python microservice.

🌐 **Live Site:** http://my-cloud-resume-ak7am-253405560927-ap-south-2-an.s3-website.ap-south-2.amazonaws.com/

---

## 🏗️ Architecture

```
Browser → S3 (Static Site) → API Gateway → Lambda (Python) → DynamoDB
```

| Layer | Service | Purpose |
|---|---|---|
| Frontend | AWS S3 | Static website hosting (HTML/CSS/JS) |
| API | AWS API Gateway | REST API endpoint |
| Backend | AWS Lambda (Python) | Visitor counter microservice |
| Database | AWS DynamoDB | Stores and increments visitor count |

---

## ✨ Features

- **Static website** hosted on AWS S3 with public access
- **Live visitor counter** — increments on every page visit
- **Serverless backend** — no EC2, no servers to manage
- **Python microservice** on Lambda connected to DynamoDB
- **REST API** exposed via API Gateway

---

## 🛠️ Tech Stack

- **Cloud:** AWS (S3, Lambda, API Gateway, DynamoDB)
- **Backend:** Python 3.x
- **Frontend:** HTML, CSS, JavaScript
- **Region:** ap-south-2 (Hyderabad)

---

## 📁 Project Structure

```
serverless-cloud-portfolio/
│
├── index.html          # Main portfolio page
├── lambda_function.py  # Python visitor counter (Lambda)
└── README.md
```

---

## 🚀 How It Works

1. The static site is hosted on **S3** and served via S3 website endpoint
2. When a visitor loads the page, JavaScript calls the **API Gateway** endpoint
3. API Gateway triggers the **Lambda function** (Python)
4. Lambda reads and increments the visitor count in **DynamoDB**
5. The updated count is returned and displayed on the page

---

## 👨‍💻 Author

**Mohammed Akram**  
BCA (Cloud Computing) — The New College, Chennai  
GitHub: [@ak7am-cr7](https://github.com/ak7am-cr7)  
LinkedIn: [linkedin.com/in/akram](https://linkedin.com/in/akram)

---

## 📌 Note

This project was built entirely using AWS cloud services as part of hands-on cloud learning. No local server or Docker container is used — everything runs serverless on AWS infrastructure.
