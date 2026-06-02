# 🤖 AI Personal Assistant with n8n, Gemini & Google Workspace

An AI-powered Personal Assistant built using **n8n**, **Google Gemini**, and multiple **Google Workspace integrations**. The assistant can understand natural language requests and autonomously interact with Gmail, Google Calendar, Google Docs, Google Sheets, Google Tasks, and Google Search to perform real-world actions.

---

## 🚀 Features

### 📅 Google Calendar Integration

Manage your schedule using natural language.

**Capabilities**

* Create calendar events
* Retrieve specific events
* List upcoming events
* Check schedule availability
* Convert relative dates into actual dates

**Example Prompts**

```text
Create a Google Calendar event named Team Meeting tomorrow at 10 AM.
```

```text
What is on my calendar next week?
```

```text
Show all events for the first week of June 2026.
```

---

### 📧 Gmail Integration

Interact with your Gmail inbox through conversational commands.

**Capabilities**

* Read emails
* Search emails
* Summarize recent emails
* Send emails
* Draft professional email responses

**Example Prompts**

```text
Summarize my latest 3 emails.
```

```text
Show unread emails from John.
```

```text
Send an email to john@example.com about tomorrow's meeting.
```

---

### 🌐 Google Search Integration

Retrieve current information from the web using SerpAPI.

**Capabilities**

* Search current events
* Get weather updates
* Retrieve stock information
* Find recent news
* Search websites and public information

**Example Prompts**

```text
What is the weather today?
```

```text
Latest AI news.
```

```text
What is the current price of Tesla stock?
```

---

### 💰 Expense Tracking with Google Sheets

Track and analyze expenses stored inside Google Sheets.

**Capabilities**

* Record expenses
* View expense history
* Generate spending summaries
* Calculate totals and averages
* Group spending by category

**Example Prompts**

```text
I spent ₹500 on food today.
```

```text
Show my total expenses this month.
```

```text
Give me a spending summary by category.
```

---

### 📄 Google Docs Integration

Create, update, retrieve, and summarize documents.

**Capabilities**

* Create notes
* Save reports
* Generate meeting summaries
* Append content to existing documents
* Read and summarize documents

**Example Prompts**

```text
Create a note file named Project Notes.
```

```text
Add a coding joke to my notes.
```

```text
Summarize my project document.
```

---

### ✅ Google Tasks Integration

Manage personal tasks and reminders.

**Capabilities**

* Create tasks
* Retrieve tasks
* View task details
* Delete tasks
* Manage reminders

**Example Prompts**

```text
Create a task to pay electricity bill tomorrow.
```

```text
Show all pending tasks.
```

```text
Delete my grocery shopping task.
```

---

## 🏗️ Workflow Architecture

```text
User
 │
 ▼
Webhook
 │
 ▼
AI Agent (Gemini)
 │
 ├── Memory Buffer
 │
 ├── Google Search (SerpAPI)
 │
 ├── Gmail Tools
 │
 ├── Google Calendar Tools
 │
 ├── Google Sheets Tools
 │
 ├── Google Docs Tools
 │
 └── Google Tasks Tools
 │
 ▼
Response to User
```

---

## 🧠 AI Agent Behavior

The AI Agent follows a strict tool-first architecture.

### Core Principles

* Always use available tools before responding.
* Never invent tool outputs.
* Use tool results as the source of truth.
* Perform multi-step reasoning when multiple tools are required.
* Convert relative dates into actual dates automatically.
* Provide concise and actionable responses.

---

## 🛠️ Technology Stack

### Workflow Automation

* n8n

### Large Language Model

* Google Gemini 2.5 Flash

### Search

* SerpAPI

### Google Workspace Services

* Gmail API
* Google Calendar API
* Google Docs API
* Google Sheets API
* Google Tasks API

### Utility Tools

* Calculator Tool
* Memory Buffer

---

## 📂 Workflow Components

### Core Nodes

| Node               | Purpose                                |
| ------------------ | -------------------------------------- |
| Webhook            | Entry point for user requests          |
| AI Agent           | Decision making and tool orchestration |
| Gemini Chat Model  | Language model                         |
| Simple Memory      | Conversation memory                    |
| Respond to Webhook | Returns final response                 |

### Gmail Tools

* Get Message
* Get Multiple Messages
* Send Message

### Calendar Tools

* Create Event
* Get Event
* Get Multiple Events

### Expense Tools

* Append Expense Row
* Retrieve Expense Rows
* Calculator

### Notes Tools

* Create Document
* Update Document
* Read Document

### Task Tools

* Create Task
* Get Single Task
* Get Multiple Tasks
* Delete Task

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/ai-personal-assistant.git
```

### 2. Import Workflow into n8n

1. Open n8n.
2. Navigate to **Workflows**.
3. Click **Import from File**.
4. Select:

```text
Personal_Assistant_Workflow.json
```

### 3. Configure Credentials

Create and connect credentials for:

* Google Gemini API
* Gmail OAuth2
* Google Calendar OAuth2
* Google Docs OAuth2
* Google Sheets OAuth2
* Google Tasks OAuth2
* SerpAPI

### 4. Activate Workflow

Enable the workflow.

### 5. Test the Webhook

Example request:

```json
{
  "message": "Summarize my latest 3 emails"
}
```

---

## 🔒 Security Considerations

Before deploying publicly, consider:

* API authentication
* User-specific memory sessions
* Per-user OAuth authorization
* Rate limiting
* Logging and monitoring
* Error handling workflows

---

## 🔮 Future Improvements

* Voice assistant support
* WhatsApp integration
* Slack integration
* Multi-user support
* Vector database memory
* RAG knowledge base
* Expense dashboards
* Daily summaries
* AI scheduling assistant

---

## 📸 Supported Use Cases

### Personal Productivity

* Calendar management
* Email management
* Task tracking

### Personal Finance

* Expense tracking
* Spending analysis

### Knowledge Management

* Notes
* Reports
* Document summaries

### Information Retrieval

* News
* Weather
* Current events
* Web search

---

## 👨‍💻 Author

Built using **n8n**, **Google Gemini**, and **Google Workspace APIs** to demonstrate an AI-powered personal productivity assistant capable of performing real-world actions through natural language conversations.

---

## 📄 License

MIT License
