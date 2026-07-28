# Smart To-Do Manager

A React-based task management app with intelligent prioritization and visual organization.

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Technical Details](#technical-details)

## Overview

Smart To-Do Manager is a React task management app that goes beyond a basic to-do list. It uses **Eisenhower Matrix prioritization**, smart filtering, and a clean visual layout to help organize tasks by urgency and importance.

### Key Highlights

- **Task Prioritization** — categorize tasks using a Now / Someday / Anyday system
- **Eisenhower Matrix View** — visualize tasks by urgency and importance
- **Smart Search & Filtering** — find tasks quickly
- **Undo Functionality** — restore accidentally deleted tasks

## Features

| Feature | Description |
|---|---|
| **Task Management** | Create, edit, complete, and delete tasks |
| **Priority System** | Now (urgent), Someday, Anyday categorization |
| **Deadline Tracking** | Optional due dates with visual indicators |
| **Smart Search** | Find tasks by name with real-time filtering |
| **Eisenhower Matrix** | 2x2 grid for urgent/important task organization |
| **Completed Tasks** | Dedicated view for finished tasks |

## Installation

### Option 1: Standalone HTML (quickest way to try it)

Download `smart-todo-standalone.html` and open it directly in any modern browser — no installation needed.

### Option 2: React Project Integration

```bash
npx create-react-app my-todo-app
cd my-todo-app
```

Replace the contents of `App.js` with the `SmartTodoApp` component, then optionally install icons:

```bash
npm install lucide-react
npm start
```

## Usage

### Adding Tasks
1. Tap "Add" in the bottom navigation
2. Enter task name, priority level, and optional deadline
3. Tap "Add Task" to save

### Managing Tasks
- **Complete**: tap the checkbox next to a task
- **Delete**: tap the delete icon (undo available)
- **Search / Filter**: use the search view to filter by priority

### Eisenhower Matrix
Tasks are grouped into four quadrants:
- Urgent & Important (do first)
- Urgent, Not Important (delegate)
- Not Urgent, Important (schedule)
- Not Urgent, Not Important (eliminate)

## Technical Details

**Built with:**
- React 18 (hooks)
- Lucide Icons
- CSS-in-JS for scoped styling
- Local Storage for persistence (standalone version)

**Browser support:** Chrome 90+, Firefox 88+, Safari 14+, Edge 90+

## Notes

This is a personal/practice project built to explore task-prioritization UX patterns (the Eisenhower Matrix) in React. Feedback and suggestions are welcome via Issues.
