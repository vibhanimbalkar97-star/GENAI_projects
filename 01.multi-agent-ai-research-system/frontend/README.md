# Multi-Agent AI Research System – Frontend

A modern React-based frontend for an AI-powered research system. It allows users to enter a research topic, monitor the progress of multiple AI agents in real time, and view structured research reports with critic feedback.

## 🚀 Features

- **Research Input:** Enter any topic to start AI-powered research.
- **Real-Time Agent Progress:** Monitor Search, Reader, Writer, and Critic agents.
- **Server-Sent Events (SSE):** Receive live progress updates from the backend.
- **Structured Research Reports:** Display AI-generated reports with Markdown formatting.
- **Critic Feedback:** View report quality scores, strengths, and improvement suggestions.
- **Clickable Sources:** Open original research source URLs.
- **Dark UI:** Professional dark-themed interface with readable typography.

## 🛠️ Tech Stack

- React.js
- Vite
- JavaScript
- Tailwind CSS
- React Markdown
- Remark GFM
- Fetch API
- Server-Sent Events (SSE)

## 📁 Folder Structure

```text
frontend/
│
├── public/
│
├── src/
│   ├── components/
│   │   ├── Navbar.jsx
│   │   ├── ResearchForm.jsx
│   │   ├── AgentProgress.jsx
│   │   └── ReportView.jsx
│   │
│   ├── pages/
│   │   └── Home.jsx
│   │
│   ├── services/
│   │   └── researchApi.js
│   │
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
│
├── .env
├── package.json
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to Frontend

```bash
cd frontend
```

### 3. Install Dependencies

```bash
npm install
```

### 4. Configure Environment Variables

Create a `.env` file in the frontend root directory:

```env
VITE_API_URL=http://localhost:8000
```

### 5. Start Development Server

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

## 🔄 Application Workflow

1. User enters a research topic.
2. Frontend sends a POST request to the FastAPI backend.
3. Fetch API reads the response as a stream.
4. SSE events update the agent progress in real time.
5. The completed research report is displayed using React Markdown.
6. Critic feedback is displayed below the report.
7. Users can click source links to access original webpages.

## 🔗 Backend API Integration

**Endpoint:**

```http
POST /api/research/stream
```

**Request Body:**

```json
{
  "topic": "Latest developments in Generative AI"
}
```

**SSE Event Types:**

| Event Type  | Purpose |
|---|---|
| status      | Updates agent progress |
| report      | Sends research report and critic feedback |
| error       | Sends error information |
| done        | Indicates completion |

## ▶️ Running the Application

Start the backend first, then start the frontend.

```bash
npm run dev
```

---

**Note:** The backend must be running for the research functionality to work.