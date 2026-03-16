# Bronze Tier Digital AI Employee

## Overview
This project is a **Bronze Tier AI Employee**, a foundational system for automating task management using a file-based workflow.  
The AI can monitor tasks in a vault, process them using predefined skills, and move them to a completed folder.  

This is the **minimum viable AI employee** setup (Bronze Tier) for building more advanced capabilities later.

---

## Features

- Automated task flow: `Inbox → Needs_Action → Done`
- Watcher script monitors the Inbox folder
- AI orchestrator calls Qwen to process tasks using skills
- Skill-based task processing for modular AI behavior
- Obsidian Vault for storing tasks and system documentation
- Basic dashboard to track system status and task counts

---

## File Structure

```text
AI_Employee/
│
├── scripts/
│   ├── watcher.py          # Watches Inbox folder for new tasks
│   └── orchestrator.py     # Calls Qwen AI to process tasks
│
├── vault/
│   └── AI_Employee_Vault/
│       ├── Inbox           # Incoming tasks
│       ├── Needs_Action    # Tasks awaiting processing
│       ├── Done            # Completed tasks
│       ├── Skills/
│       │   └── process_task.md   # AI instructions for processing tasks
│       ├── Dashboard.md           # Task counts & system status
│       └── Company_Handbook.md   # Rules and guidelines for AI behavior
│
└── logs/                 # Logs for tracking AI activity