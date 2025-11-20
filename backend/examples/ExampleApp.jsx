// Example React component showing how to use the API
// This demonstrates the main use cases you mentioned

import { useState, useEffect } from 'react';
import { getAllData, addTeamMember, createTask, autoAssignTask } from './services/api';

function App() {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);

    // Load all data on component mount (replaces hardcoded appData.json)
    useEffect(() => {
        fetchData();
    }, []);

    const fetchData = async () => {
        try {
            setLoading(true);
            const result = await getAllData();
            setData(result);
        } catch (error) {
            console.error('Error fetching data:', error);
        } finally {
            setLoading(false);
        }
    };

    // Example: Add team member
    const handleAddTeamMember = async () => {
        const newMember = {
            name: 'John Doe',
            role: 'Developer',
            status: 'online',
            skills: ['React', 'Node.js']
        };

        try {
            const member = await addTeamMember(newMember);
            console.log('Member added:', member);

            // Refresh data to show new member
            fetchData();
        } catch (error) {
            console.error('Error adding member:', error);
        }
    };

    // Example: Create task
    const handleCreateTask = async () => {
        const newTask = {
            title: 'Implement new feature',
            priority: 'high',
            assignedTo: '2', // Team member ID
            requiredSkills: ['React', 'TypeScript']
        };

        try {
            const task = await createTask(newTask);
            console.log('Task created:', task);

            // Refresh data
            fetchData();
        } catch (error) {
            console.error('Error creating task:', error);
        }
    };

    // Example: AI auto-assign task (future feature)
    const handleAutoAssign = async (taskId) => {
        try {
            // Get suggestion first
            const suggestion = await autoAssignTask(taskId, false);
            console.log('Suggested assignment:', suggestion);

            // Confirm with user
            const confirmed = window.confirm(
                `Assign to ${suggestion.member_name}? (Confidence: ${suggestion.confidence})`
            );

            if (confirmed) {
                // Apply the assignment
                await autoAssignTask(taskId, true);
                fetchData();
            }
        } catch (error) {
            console.error('Error auto-assigning:', error);
        }
    };

    if (loading) {
        return <div>Loading...</div>;
    }

    if (!data) {
        return <div>No data available</div>;
    }

    return (
        <div className="App">
            <h1>Project Management</h1>

            {/* Team Members Section */}
            <section>
                <h2>Team Members ({data.teamMembers.length})</h2>
                <button onClick={handleAddTeamMember}>
                    Add Team Member
                </button>
                <ul>
                    {data.teamMembers.map(member => (
                        <li key={member.id}>
                            {member.name} - {member.role} ({member.status})
                        </li>
                    ))}
                </ul>
            </section>

            {/* Tasks Section */}
            <section>
                <h2>Task Templates ({data.taskTemplates.length})</h2>
                <button onClick={handleCreateTask}>
                    Create Task
                </button>
                <ul>
                    {data.taskTemplates.map((template, index) => (
                        <li key={index}>
                            {template.title} - Priority: {template.priority}
                        </li>
                    ))}
                </ul>
            </section>

            {/* Prompts Section */}
            <section>
                <h2>Prompt History ({data.promptHistory.length})</h2>
                <ul>
                    {data.promptHistory.map(prompt => (
                        <li key={prompt.id}>
                            <strong>{prompt.text}</strong>
                            <p>Status: {prompt.status}</p>
                            <p>Tasks: {prompt.tasks.length}</p>
                        </li>
                    ))}
                </ul>
            </section>
        </div>
    );
}

export default App;
