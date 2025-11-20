# Data Format Documentation

This document explains the data structure used throughout the application and how to modify it.

## 📁 Data Location

All application data is stored in: **`src/data/appData.json`**

---

## 📊 Complete Data Structure

```json
{
  "teamMembers": [...],
  "activePrompt": {...},
  "promptHistory": [...]
}
```

---

## 1️⃣ Team Members

**Location in JSON**: `teamMembers` (array)

**Used in**: Sidebar (`AppSidebar.tsx`), Task assignments in main page

### Structure:
```json
{
  "id": "string",              // Unique identifier
  "name": "string",            // Full name
  "role": "string",            // Job title
  "avatar": "string",          // Image path (relative to /public)
  "status": "string"           // Online status
}
```

### Status Values:
- `"online"` → 🟢 Green dot
- `"busy"` → 🔴 Red dot
- `"offline"` → ⚫ Gray dot

### Example:
```json
{
  "id": "1",
  "name": "Musharof",
  "role": "Owner",
  "avatar": "/images/user/owner.jpg",
  "status": "online"
}
```

### How to Add a New Team Member:
1. Open `src/data/appData.json`
2. Add a new object to the `teamMembers` array:
```json
{
  "id": "9",
  "name": "New Member Name",
  "role": "Job Title",
  "avatar": "/images/user/user-08.jpg",
  "status": "online"
}
```
3. Save the file - the UI will update automatically

---

## 2️⃣ Active Prompt

**Location in JSON**: `activePrompt` (single object or `null`)

**Used in**: Main page top section (pending approval area)

### Structure:
```json
{
  "id": "string",              // Unique identifier
  "text": "string",            // Prompt description
  "timestamp": "string",       // ISO 8601 format
  "status": "string",          // Status value
  "tasks": [...]               // Array of task objects
}
```

### Status Values:
- `"pending"` → 🟠 Orange badge (waiting for approval)
- `"approved"` → 🟢 Green badge
- `"rejected"` → 🔴 Red badge

### Timestamp Format:
Use ISO 8601 format: `"2025-11-20T00:15:00Z"`

### Example:
```json
{
  "id": "active-001",
  "text": "Develop a new user authentication system with OAuth integration",
  "timestamp": "2025-11-20T00:15:00Z",
  "status": "pending",
  "tasks": [
    {
      "id": "task-1",
      "title": "Design authentication UI/UX flows",
      "assignedTo": "3",
      "priority": "high",
      "completed": false
    }
  ]
}
```

### How to Set Active Prompt:
- Set `activePrompt` to an object to show it
- Set `activePrompt` to `null` to hide it
- When user clicks "Approve", it moves to `promptHistory`

---

## 3️⃣ Tasks

**Location in JSON**: Inside `activePrompt.tasks` or `promptHistory[].tasks`

**Used in**: Task checklists in both active prompt and history

### Structure:
```json
{
  "id": "string",              // Unique task identifier
  "title": "string",           // Task description
  "assignedTo": "string",      // Team member ID (references teamMembers[].id)
  "priority": "string",        // Priority level
  "completed": boolean         // Completion status
}
```

### Priority Values:
- `"high"` → 🔴 Red badge
- `"medium"` → 🟡 Yellow badge
- `"low"` → 🟢 Green badge

### Completed Values:
- `true` → ✅ Checked checkbox, strikethrough text, green background
- `false` → ⬜ Empty checkbox, normal text

### Example:
```json
{
  "id": "task-1",
  "title": "Design authentication UI/UX flows",
  "assignedTo": "3",
  "priority": "high",
  "completed": false
}
```

### Important Notes:
- `assignedTo` must match a valid team member `id`
- If the team member doesn't exist, their avatar won't show
- Users can check/uncheck tasks by clicking them

---

## 4️⃣ Prompt History

**Location in JSON**: `promptHistory` (array)

**Used in**: Main page history section (below active prompt)

### Structure:
```json
{
  "id": "string",              // Unique identifier
  "text": "string",            // Prompt description
  "timestamp": "string",       // ISO 8601 format
  "status": "string",          // Status value
  "tasks": [...]               // Array of task objects
}
```

### Status Values:
- `"approved"` → 🟢 Green badge
- `"completed"` → 🔵 Blue badge
- `"in-progress"` → 🟡 Yellow badge

### Example:
```json
{
  "id": "101",
  "text": "Create a comprehensive dashboard for analytics",
  "timestamp": "2025-11-18T10:30:00Z",
  "status": "approved",
  "tasks": [
    {
      "id": "task-101-1",
      "title": "Design dashboard layout",
      "assignedTo": "3",
      "priority": "high",
      "completed": true
    },
    {
      "id": "task-101-2",
      "title": "Implement real-time data",
      "assignedTo": "2",
      "priority": "high",
      "completed": false
    }
  ]
}
```

### Progress Calculation:
The progress bar automatically calculates:
```
progress = (completed tasks / total tasks) × 100
```

---

## 🎨 Visual Reference

### Team Member Status Indicators:
```
🟢 online  → Green dot (right side of avatar)
🔴 busy    → Red dot
⚫ offline → Gray dot
```

### Priority Badges:
```
🔴 high   → Red background, red text
🟡 medium → Yellow background, yellow text
🟢 low    → Green background, green text
```

### Status Badges:
```
🟠 pending     → Orange
🟢 approved    → Green
🔵 completed   → Blue
🟡 in-progress → Yellow
```

---

## 🔧 Common Operations

### Add a New Team Member:
```json
// In teamMembers array
{
  "id": "9",
  "name": "Jane Smith",
  "role": "QA Engineer",
  "avatar": "/images/user/user-09.jpg",
  "status": "online"
}
```

### Create a New Active Prompt:
```json
// Replace activePrompt object
{
  "id": "active-002",
  "text": "Your new prompt description",
  "timestamp": "2025-11-20T10:00:00Z",
  "status": "pending",
  "tasks": [
    {
      "id": "task-new-1",
      "title": "First task",
      "assignedTo": "1",
      "priority": "high",
      "completed": false
    }
  ]
}
```

### Add a Prompt to History:
```json
// Add to promptHistory array
{
  "id": "104",
  "text": "Historical prompt",
  "timestamp": "2025-11-19T15:00:00Z",
  "status": "approved",
  "tasks": [...]
}
```

### Mark a Task as Completed:
```json
// Change completed field
{
  "id": "task-1",
  "title": "Task name",
  "assignedTo": "2",
  "priority": "medium",
  "completed": true  // Changed from false to true
}
```

---

## 🚀 Quick Start

1. **Open the data file**: `src/data/appData.json`
2. **Make your changes** following the formats above
3. **Save the file**
4. **Refresh the browser** - changes appear immediately!

---

## ⚠️ Important Notes

1. **IDs must be unique** - Don't duplicate IDs within the same array
2. **assignedTo must reference existing team member** - Use valid team member IDs
3. **Use ISO 8601 for timestamps** - Format: `"2025-11-20T10:30:00Z"`
4. **Status values are case-sensitive** - Use exact values shown above
5. **Avatar paths are relative to /public** - Start with `/images/user/`
6. **JSON must be valid** - Use a JSON validator if you get errors

---

## 📝 Example Complete Data File

```json
{
  "teamMembers": [
    {
      "id": "1",
      "name": "Musharof",
      "role": "Owner",
      "avatar": "/images/user/owner.jpg",
      "status": "online"
    },
    {
      "id": "2",
      "name": "Sarah Williams",
      "role": "Developer",
      "avatar": "/images/user/user-04.jpg",
      "status": "busy"
    }
  ],
  "activePrompt": {
    "id": "active-001",
    "text": "Build authentication system",
    "timestamp": "2025-11-20T00:15:00Z",
    "status": "pending",
    "tasks": [
      {
        "id": "task-1",
        "title": "Design UI",
        "assignedTo": "1",
        "priority": "high",
        "completed": false
      }
    ]
  },
  "promptHistory": [
    {
      "id": "101",
      "text": "Create dashboard",
      "timestamp": "2025-11-18T10:30:00Z",
      "status": "approved",
      "tasks": [
        {
          "id": "task-101-1",
          "title": "Design layout",
          "assignedTo": "2",
          "priority": "high",
          "completed": true
        }
      ]
    }
  ]
}
```

---

## 🆘 Troubleshooting

**Problem**: Team member avatar doesn't show  
**Solution**: Check that the avatar path exists in `/public/images/user/`

**Problem**: Task shows "undefined" for team member  
**Solution**: Verify `assignedTo` ID matches a team member's `id`

**Problem**: Page shows error after editing JSON  
**Solution**: Validate your JSON at jsonlint.com - you may have a syntax error

**Problem**: Changes don't appear  
**Solution**: Hard refresh the browser (Ctrl+Shift+R or Cmd+Shift+R)

---

## 📚 Related Files

- **Data File**: `src/data/appData.json`
- **Main Page**: `src/app/(admin)/page.tsx`
- **Sidebar**: `src/layout/AppSidebar.tsx`
- **User Dropdown**: `src/components/header/UserDropdown.tsx`

---

**Need help?** Check the comments at the top of each component file for detailed documentation!
