# Latest Updates - Individual Task Approval & Auto-Generation

## 🎉 New Features Implemented

### 1. **Individual Task Approval System** ✅

Each task now has its own independent approve button!

#### How it Works:
- **Before**: Single "Approve & Assign Tasks" button for entire prompt
- **Now**: Each task has an individual "Approve" button
- Tasks can be approved independently
- Visual feedback shows approved vs pending tasks
- "Submit All Tasks" button only enables when ALL tasks are approved

#### Visual Indicators:
- **Pending Task**: White/gray background, blue "Approve" button
- **Approved Task**: Green background, green "Approved" badge with checkmark
- **Header Counter**: Shows "X/Y approved" to track progress

#### User Flow:
1. User creates a prompt
2. Tasks are auto-generated
3. User reviews each task individually
4. User clicks "Approve" on each task they want to assign
5. Once all tasks are approved, "Submit All Tasks" button becomes active
6. User clicks "Submit All Tasks" to move to history

---

### 2. **Auto-Task Generation from Templates** ✅

Tasks are now automatically generated when you create a new prompt!

#### Task Templates Location:
`src/data/appData.json` → `taskTemplates` array

#### Template Structure:
```json
{
  "title": "Task description",
  "assignedTo": "team_member_id",
  "priority": "high|medium|low"
}
```

#### Current Templates (6 tasks):
1. **Design UI/UX and wireframes** → Designer (high priority)
2. **Implement frontend components** → Frontend Dev (high priority)
3. **Build backend API and services** → Backend Dev (high priority)
4. **Write unit and integration tests** → QA Engineer (medium priority)
5. **Configure deployment pipeline** → DevOps (medium priority)
6. **Code review and optimization** → Lead Developer (low priority)

#### How It Works:
1. User types a prompt and clicks send
2. System automatically generates 6 tasks from templates
3. Each task gets a unique ID based on the prompt ID
4. All tasks start with `completed: false` and `approved: false`
5. Tasks appear in the Active Prompt section ready for review

---

## 📊 Updated Data Structure

### Task Object (New Fields):
```json
{
  "id": "string",
  "title": "string",
  "assignedTo": "string",
  "priority": "high|medium|low",
  "completed": boolean,
  "approved": boolean        // NEW: Individual approval status
}
```

### Task Templates (New Section):
```json
{
  "taskTemplates": [
    {
      "title": "Task description",
      "assignedTo": "team_member_id",
      "priority": "priority_level"
    }
  ]
}
```

---

## 🎨 UI/UX Improvements

### Active Prompt Section:
- **Header Badge**: Shows "Ready to Submit" when all tasks approved, otherwise "Pending Review"
- **Task Counter**: Displays "X/Y approved" in section header
- **Individual Approve Buttons**: Each task has its own approve button
- **Visual States**:
  - Pending: White background, blue approve button
  - Approved: Green background, green badge
- **Submit Button**: Disabled (gray) until all tasks approved, then enabled (brand color)

### Buttons:
- **Approve** (per task): Blue brand color, checkmark icon
- **Approved** (per task): Green badge, checkmark icon, read-only
- **Submit All Tasks**: Only active when all tasks approved
- **Discard**: Removes active prompt without saving

---

## 🔧 How to Customize

### Add/Modify Task Templates:

Edit `src/data/appData.json`:

```json
{
  "taskTemplates": [
    {
      "title": "Your custom task description",
      "assignedTo": "3",  // Team member ID
      "priority": "high"  // high, medium, or low
    },
    // Add more templates...
  ]
}
```

### Change Number of Auto-Generated Tasks:
- Add more objects to `taskTemplates` array = more tasks
- Remove objects = fewer tasks
- Each template creates one task per prompt

### Assign to Different Team Members:
- Change `assignedTo` value to any valid team member ID
- IDs: "1" (Owner), "2" (Lead Dev), "3" (Designer), "4" (PM), "5" (Frontend), "6" (Backend), "7" (QA), "8" (DevOps)

---

## 🚀 Workflow Example

### Creating a New Prompt:

1. **User types**: "Build a mobile app for task management"
2. **User clicks**: Send button (or Ctrl+Enter)
3. **System generates**: 6 tasks automatically from templates
4. **Active Prompt appears** with all tasks listed

### Reviewing Tasks:

1. **User reviews** first task: "Design UI/UX and wireframes"
2. **User clicks** "Approve" button next to the task
3. **Task turns green** with "Approved" badge
4. **Counter updates**: "1/6 approved"
5. **User repeats** for all 6 tasks

### Submitting:

1. **All tasks approved**: Counter shows "6/6 approved"
2. **"Submit All Tasks" button** becomes active (blue)
3. **User clicks** "Submit All Tasks"
4. **Prompt moves** to history section
5. **Active prompt area** clears, ready for next prompt

---

## ✨ Key Benefits

### For Users:
✅ **Granular Control**: Approve tasks individually, not all-or-nothing  
✅ **Visual Feedback**: Clear indication of what's approved  
✅ **Flexibility**: Can review and approve at own pace  
✅ **Auto-Generation**: No manual task creation needed  
✅ **Consistency**: Same task structure for every prompt  

### For Teams:
✅ **Standardization**: Every project gets same task breakdown  
✅ **Fair Distribution**: Tasks auto-assigned to appropriate roles  
✅ **Accountability**: Clear ownership from the start  
✅ **Tracking**: Easy to see approval progress  

---

## 📝 Technical Details

### State Management:
```typescript
// Each task tracks its own approval status
const [activePrompt, setActivePrompt] = useState<Prompt | null>(null);

// Approve individual task
const handleApproveTask = (taskId: string) => {
  setActivePrompt({
    ...activePrompt,
    tasks: activePrompt.tasks.map((task) =>
      task.id === taskId ? { ...task, approved: true } : task
    ),
  });
};

// Check if all tasks approved
const allTasksApproved = activePrompt?.tasks.every((task) => task.approved);
```

### Task Generation:
```typescript
const generateTasksFromTemplates = (promptId: string): Task[] => {
  return taskTemplates.map((template, index) => ({
    id: `${promptId}-task-${index + 1}`,
    title: template.title,
    assignedTo: template.assignedTo,
    priority: template.priority,
    completed: false,
    approved: false,
  }));
};
```

---

## 🎯 What's Next?

Potential future enhancements:
- Edit task details before approval
- Add/remove tasks from active prompt
- Multiple task template sets for different project types
- Task dependencies (approve task A before task B)
- Bulk approve/reject options
- Task comments/notes

---

## ✅ Summary

**What Changed:**
1. ✅ Individual approve buttons for each task
2. ✅ Auto-task generation from templates
3. ✅ Visual feedback for approved tasks
4. ✅ Submit button only active when all tasks approved
5. ✅ Task templates in JSON for easy customization

**Result:**
A more flexible, user-friendly task approval system with automatic task generation that saves time and ensures consistency across all prompts!
