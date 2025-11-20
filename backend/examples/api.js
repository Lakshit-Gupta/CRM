// Example React component showing how to integrate with the Flask backend
// Save this as: src/services/api.js

const API_URL = 'http://localhost:5000/api';

// ============= HELPER FUNCTION =============

async function apiCall(endpoint, options = {}) {
  const response = await fetch(`${API_URL}${endpoint}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'API request failed');
  }

  return response.json();
}

// ============= DATA ENDPOINTS =============

export const getAllData = async () => {
  return apiCall('/data/all');
};

export const getStats = async () => {
  return apiCall('/data/stats');
};

// ============= TEAM MEMBER ENDPOINTS =============

export const getTeamMembers = async () => {
  return apiCall('/team/members');
};

export const addTeamMember = async (memberData) => {
  return apiCall('/team/members', {
    method: 'POST',
    body: JSON.stringify(memberData),
  });
};

export const updateTeamMember = async (memberId, memberData) => {
  return apiCall(`/team/members/${memberId}`, {
    method: 'PUT',
    body: JSON.stringify(memberData),
  });
};

export const deleteTeamMember = async (memberId) => {
  return apiCall(`/team/members/${memberId}`, {
    method: 'DELETE',
  });
};

// ============= TASK ENDPOINTS =============

export const createTask = async (taskData) => {
  return apiCall('/tasks/', {
    method: 'POST',
    body: JSON.stringify(taskData),
  });
};

export const updateTask = async (taskId, taskData) => {
  return apiCall(`/tasks/${taskId}`, {
    method: 'PUT',
    body: JSON.stringify(taskData),
  });
};

// ============= AI ENDPOINTS =============

export const autoAssignTask = async (taskId, apply = false) => {
  return apiCall(`/ai/assign/${taskId}?apply=${apply}`, {
    method: 'POST',
  });
};
