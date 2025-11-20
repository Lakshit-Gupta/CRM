/**
 * API Service for Flask Backend Integration
 * 
 * This service handles all API calls to the Flask backend.
 * Base URL can be configured via environment variable.
 */

// Backend API base URL - configure in .env.local
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5000/api';

/**
 * Generic fetch wrapper with error handling
 */
async function fetchAPI<T>(
    endpoint: string,
    options?: RequestInit
): Promise<T> {
    const url = `${API_BASE_URL}${endpoint}`;

    try {
        const response = await fetch(url, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options?.headers,
            },
        });

        if (!response.ok) {
            const error = await response.json().catch(() => ({
                error: `HTTP ${response.status}: ${response.statusText}`,
            }));
            throw new Error(error.error || error.message || 'API request failed');
        }

        return await response.json();
    } catch (error) {
        console.error(`API Error (${endpoint}):`, error);
        throw error;
    }
}

// ============================================================================
// TEAM MEMBERS API
// ============================================================================

export interface TeamMember {
    id: string;
    name: string;
    role: string;
    avatar: string;
    status: 'online' | 'busy' | 'offline';
    skills?: string[];
    workload_score?: number;
    performance_score?: number;
}

export const teamMembersAPI = {
    /**
     * Get all team members
     */
    getAll: () => fetchAPI<TeamMember[]>('/team/members'),

    /**
     * Get a specific team member by ID
     */
    getById: (id: string) => fetchAPI<TeamMember>(`/team/members/${id}`),

    /**
     * Add a new team member
     */
    create: (member: Omit<TeamMember, 'id'>) =>
        fetchAPI<TeamMember>('/team/members', {
            method: 'POST',
            body: JSON.stringify(member),
        }),

    /**
     * Update a team member
     */
    update: (id: string, updates: Partial<TeamMember>) =>
        fetchAPI<TeamMember>(`/team/members/${id}`, {
            method: 'PUT',
            body: JSON.stringify(updates),
        }),

    /**
     * Delete a team member
     */
    delete: (id: string) =>
        fetchAPI<{ message: string }>(`/team/members/${id}`, {
            method: 'DELETE',
        }),

    /**
     * Get team member workload
     */
    getWorkload: (id: string) =>
        fetchAPI<{
            member_id: string;
            name: string;
            active_tasks: number;
            workload_score: number;
            skills: string[];
        }>(`/team/members/${id}/workload`),
};

// ============================================================================
// TASKS API
// ============================================================================

export interface Task {
    id: string;
    title: string;
    assignedTo?: string;
    priority: 'high' | 'medium' | 'low';
    completed: boolean;
    approved: boolean;
    promptId?: string;
    autoAssigned?: boolean;
    estimatedHours?: number;
    requiredSkills?: string[];
}

export interface TaskTemplate {
    title: string;
    assignedTo: string;
    priority: 'high' | 'medium' | 'low';
}

export const tasksAPI = {
    /**
     * Get all tasks
     */
    getAll: () => fetchAPI<Task[]>('/tasks/'),

    /**
     * Get a specific task by ID
     */
    getById: (id: string) => fetchAPI<Task>(`/tasks/${id}`),

    /**
     * Create a new task
     */
    create: (task: Omit<Task, 'id'>) =>
        fetchAPI<Task>('/tasks/', {
            method: 'POST',
            body: JSON.stringify(task),
        }),

    /**
     * Update a task
     */
    update: (id: string, updates: Partial<Task>) =>
        fetchAPI<Task>(`/tasks/${id}`, {
            method: 'PUT',
            body: JSON.stringify(updates),
        }),

    /**
     * Delete a task
     */
    delete: (id: string) =>
        fetchAPI<{ message: string }>(`/tasks/${id}`, {
            method: 'DELETE',
        }),

    /**
     * Get tasks by team member
     */
    getByMember: (memberId: string) =>
        fetchAPI<Task[]>(`/tasks/by-member/${memberId}`),

    /**
     * Get tasks by prompt
     */
    getByPrompt: (promptId: string) =>
        fetchAPI<Task[]>(`/tasks/by-prompt/${promptId}`),

    /**
     * Get task templates
     */
    getTemplates: () => fetchAPI<TaskTemplate[]>('/tasks/templates'),

    /**
     * Create a task template
     */
    createTemplate: (template: TaskTemplate) =>
        fetchAPI<TaskTemplate>('/tasks/templates', {
            method: 'POST',
            body: JSON.stringify(template),
        }),
};

// ============================================================================
// PROMPTS API
// ============================================================================

export interface Prompt {
    id: string;
    text: string;
    timestamp: string;
    status: 'pending' | 'approved' | 'rejected';
    tasks?: Task[];
}

export const promptsAPI = {
    /**
     * Get all prompts
     */
    getAll: () => fetchAPI<Prompt[]>('/prompts/'),

    /**
     * Get a specific prompt by ID
     */
    getById: (id: string) => fetchAPI<Prompt>(`/prompts/${id}`),

    /**
     * Create a new prompt
     */
    create: (prompt: Omit<Prompt, 'id' | 'timestamp'>) =>
        fetchAPI<Prompt>('/prompts/', {
            method: 'POST',
            body: JSON.stringify(prompt),
        }),

    /**
     * Update a prompt
     */
    update: (id: string, updates: Partial<Prompt>) =>
        fetchAPI<Prompt>(`/prompts/${id}`, {
            method: 'PUT',
            body: JSON.stringify(updates),
        }),

    /**
     * Delete a prompt
     */
    delete: (id: string) =>
        fetchAPI<{ message: string }>(`/prompts/${id}`, {
            method: 'DELETE',
        }),

    /**
     * Get the active prompt
     */
    getActive: () => fetchAPI<Prompt | null>('/prompts/active'),
};

// ============================================================================
// DATA API
// ============================================================================

export interface AppData {
    teamMembers: TeamMember[];
    taskTemplates: TaskTemplate[];
    activePrompt: Prompt | null;
    promptHistory: Prompt[];
}

export interface ProjectStats {
    totalMembers: number;
    totalTasks: number;
    completedTasks: number;
    pendingTasks: number;
    totalPrompts: number;
    completionRate: number;
}

export const dataAPI = {
    /**
     * Get all application data (replaces appData.json)
     */
    getAll: () => fetchAPI<AppData>('/data/all'),

    /**
     * Get project statistics
     */
    getStats: () => fetchAPI<ProjectStats>('/data/stats'),
};

// ============================================================================
// AI API
// ============================================================================

export interface AssignmentSuggestion {
    task_id: string;
    assigned_to: string;
    member_name: string;
    confidence: number;
    reason: string;
    applied: boolean;
}

export interface ProcessPromptResponse {
    success: boolean;
    prompt_id: string;
    assignments: Task[];
    total_tasks: number;
    error?: string;
}

export const aiAPI = {
    /**
     * Process a user prompt with the agentic AI system
     * This will decompose the prompt into tasks and assign them to team members
     */
    processPrompt: (promptText: string) =>
        fetchAPI<ProcessPromptResponse>('/ai/process-prompt', {
            method: 'POST',
            body: JSON.stringify({ text: promptText }),
        }),

    /**
     * Accept task assignments for a prompt
     */
    acceptAssignment: (promptId: string) =>
        fetchAPI<{ success: boolean; message: string; tasks_approved: number }>(
            `/ai/accept-assignment/${promptId}`,
            {
                method: 'POST',
            }
        ),

    /**
     * Reject task assignments for a prompt
     */
    rejectAssignment: (promptId: string) =>
        fetchAPI<{ success: boolean; message: string }>(
            `/ai/reject-assignment/${promptId}`,
            {
                method: 'POST',
            }
        ),

    /**
     * Retry task assignment for a prompt
     */
    retryAssignment: (promptId: string) =>
        fetchAPI<ProcessPromptResponse>(`/ai/retry-assignment/${promptId}`, {
            method: 'POST',
        }),

    /**
     * Auto-assign a task to the best team member
     */
    assignTask: (taskId: string, apply: boolean = false) =>
        fetchAPI<AssignmentSuggestion>(
            `/ai/assign/${taskId}${apply ? '?apply=true' : ''}`
            , {
                method: 'POST',
            }),

    /**
     * Get assignment suggestions for multiple tasks
     */
    suggestAssignments: (taskIds: string[]) =>
        fetchAPI<{
            suggestions: AssignmentSuggestion[];
            count: number;
        }>('/ai/suggest-assignments', {
            method: 'POST',
            body: JSON.stringify({ task_ids: taskIds }),
        }),

    /**
     * Calculate workload for a team member
     */
    calculateWorkload: (memberId: string) =>
        fetchAPI<{
            member_id: string;
            name: string;
            workload_score: number;
        }>(`/ai/workload/calculate/${memberId}`),

    /**
     * Calculate workload for all team members
     */
    calculateAllWorkloads: () =>
        fetchAPI<{
            results: Array<{
                member_id: string;
                name: string;
                workload_score: number;
            }>;
            count: number;
        }>('/ai/workload/calculate-all', {
            method: 'POST',
        }),
};

// ============================================================================
// EXPORT ALL
// ============================================================================

export default {
    teamMembers: teamMembersAPI,
    tasks: tasksAPI,
    prompts: promptsAPI,
    data: dataAPI,
    ai: aiAPI,
};
