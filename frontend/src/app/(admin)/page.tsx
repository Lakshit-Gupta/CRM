/**
 * TEAM PROMPT ASSIGNMENT INTERFACE - AGENTIC AI POWERED
 * 
 * This component manages prompt creation, task assignment using LangChain/LangGraph,
 * and progress tracking with full backend integration.
 */

"use client";
import React, { useState, useEffect, useRef, useMemo } from "react";
import Image from "next/image";
import { useRouter } from "next/navigation";
import { useTeamMembers } from "@/context/TeamMembersContext";
import { useSearch } from "@/context/SearchContext";
import { aiAPI, promptsAPI, tasksAPI, Task as APITask, Prompt as APIPrompt } from "@/services/api";

type Task = APITask;
type Prompt = APIPrompt;

export default function Home() {
  const [promptText, setPromptText] = useState("");
  const [prompts, setPrompts] = useState<Prompt[]>([]);
  const [activePrompt, setActivePrompt] = useState<Prompt | null>(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const historyEndRef = useRef<HTMLDivElement>(null);
  const { teamMembers } = useTeamMembers();
  const { searchQuery } = useSearch();
  const router = useRouter();

  // 🔐 Redirect user to /signin if no JWT token found
  useEffect(() => {
    const token = typeof window !== "undefined" 
      ? localStorage.getItem("token") 
      : null;

    if (!token) {
      router.push("/signin");
    }
  }, [router]);

  // Load prompts from backend on mount
  useEffect(() => {
    const loadPrompts = async () => {
      try {
        const allPrompts = await promptsAPI.getAll();
        // Separate active and history
        const pending = allPrompts.find(p => p.status === 'pending');
        const history = allPrompts.filter(p => p.status !== 'pending');

        setActivePrompt(pending || null);
        setPrompts(history);
      } catch (error) {
        console.error("Error loading prompts:", error);
        setError("Failed to load prompts from backend");
      }
    };

    loadPrompts();
  }, []);

  // Filter prompts based on search query
  const filteredPrompts = useMemo(() => {
    if (!searchQuery.trim()) {
      return prompts;
    }

    const query = searchQuery.toLowerCase();
    return prompts.filter((prompt) => {
      // Search in prompt text
      if (prompt.text.toLowerCase().includes(query)) {
        return true;
      }

      // Search in task titles
      const hasMatchingTask = prompt.tasks?.some((task) =>
        task.title.toLowerCase().includes(query)
      );

      return hasMatchingTask;
    });
  }, [prompts, searchQuery]);

  const handleSendPrompt = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (promptText.trim() && !isProcessing) {
      setIsProcessing(true);
      setError(null);

      try {
        // Call the agentic AI backend
        const result = await aiAPI.processPrompt(promptText);

        if (result.success) {
          // Fetch the created prompt with tasks
          const newPrompt = await promptsAPI.getById(result.prompt_id);
          setActivePrompt(newPrompt);
          setPromptText("");
        } else {
          setError(result.error || "Failed to process prompt");
        }
      } catch (error: any) {
        console.error("Error processing prompt:", error);
        setError(error.message || "Failed to process prompt. Please try again.");
      } finally {
        setIsProcessing(false);
      }
    }
  };

  const handleAcceptAssignment = async () => {
    if (!activePrompt) return;

    setIsProcessing(true);
    setError(null);

    try {
      await aiAPI.acceptAssignment(activePrompt.id);

      // Refresh the prompt to get updated status
      const updatedPrompt = await promptsAPI.getById(activePrompt.id);

      // Move to history
      setPrompts([updatedPrompt, ...prompts]);
      setActivePrompt(null);
    } catch (error: any) {
      console.error("Error accepting assignment:", error);
      setError(error.message || "Failed to accept assignment");
    } finally {
      setIsProcessing(false);
    }
  };

  const handleRejectAssignment = async () => {
    if (!activePrompt) return;

    setIsProcessing(true);
    setError(null);

    try {
      await aiAPI.rejectAssignment(activePrompt.id);

      // Refresh the prompt to get updated status
      const updatedPrompt = await promptsAPI.getById(activePrompt.id);

      // Move to history
      setPrompts([updatedPrompt, ...prompts]);
      setActivePrompt(null);
    } catch (error: any) {
      console.error("Error rejecting assignment:", error);
      setError(error.message || "Failed to reject assignment");
    } finally {
      setIsProcessing(false);
    }
  };

  const handleRetryAssignment = async () => {
    if (!activePrompt) return;

    setIsProcessing(true);
    setError(null);

    try {
      const result = await aiAPI.retryAssignment(activePrompt.id);

      if (result.success) {
        // Refresh the prompt with new assignments
        const updatedPrompt = await promptsAPI.getById(result.prompt_id);
        setActivePrompt(updatedPrompt);
      } else {
        setError(result.error || "Failed to retry assignment");
      }
    } catch (error: any) {
      console.error("Error retrying assignment:", error);
      setError(error.message || "Failed to retry assignment");
    } finally {
      setIsProcessing(false);
    }
  };

  const handleDeletePrompt = async (promptId: string) => {
    if (!confirm('Are you sure you want to delete this prompt and all its tasks?')) {
      return;
    }

    try {
      await promptsAPI.delete(promptId);
      // Remove from local state
      setPrompts(prevPrompts => prevPrompts.filter(p => p.id !== promptId));
    } catch (error: any) {
      console.error('Error deleting prompt:', error);
      setError(error.message || 'Failed to delete prompt');
    }
  };

  const handleToggleTask = async (promptId: string, taskId: string) => {
    try {
      // Find the task
      const prompt = prompts.find(p => p.id === promptId);
      const task = prompt?.tasks?.find(t => t.id === taskId);

      if (task) {
        // Toggle completion status
        await tasksAPI.update(taskId, { completed: !task.completed });

        // Update local state
        setPrompts(prevPrompts =>
          prevPrompts.map(p => {
            if (p.id === promptId) {
              return {
                ...p,
                tasks: p.tasks?.map(t =>
                  t.id === taskId ? { ...t, completed: !t.completed } : t
                ) || []
              };
            }
            return p;
          })
        );
      }
    } catch (error) {
      console.error("Error toggling task:", error);
    }
  };

  const handleToggleActiveTask = async (taskId: string) => {
    if (!activePrompt) return;

    try {
      const task = activePrompt.tasks?.find(t => t.id === taskId);

      if (task) {
        // Toggle completion status
        await tasksAPI.update(taskId, { completed: !task.completed });

        // Update local state
        setActivePrompt({
          ...activePrompt,
          tasks: activePrompt.tasks?.map(t =>
            t.id === taskId ? { ...t, completed: !t.completed } : t
          ) || []
        });
      }
    } catch (error) {
      console.error("Error toggling active task:", error);
    }
  };

  const formatTimestamp = (timestamp: string) => {
    const date = new Date(timestamp);
    return date.toLocaleString("en-US", {
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      handleSendPrompt();
    }
  };

  const getTeamMemberById = (id: string) => {
    return teamMembers.find((member) => member.id === id);
  };

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case "high":
        return "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400";
      case "medium":
        return "bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-400";
      case "low":
        return "bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400";
      default:
        return "bg-gray-100 text-gray-700 dark:bg-gray-800 dark:text-gray-400";
    }
  };

  useEffect(() => {
    historyEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [prompts]);

  return (
    <div className="flex flex-col h-[calc(100vh-120px)] gap-6">
      {/* Error Display */}
      {error && (
        <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-4">
          <div className="flex items-center gap-2">
            <svg className="w-5 h-5 text-red-600 dark:text-red-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <p className="text-sm text-red-800 dark:text-red-200">{error}</p>
            <button onClick={() => setError(null)} className="ml-auto text-red-600 dark:text-red-400 hover:text-red-800">
              <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>
      )}

      {/* Active Prompt Section */}
      {activePrompt && (
        <div className="bg-gradient-to-br from-brand-500/10 to-brand-600/5 dark:from-brand-500/20 dark:to-brand-600/10 rounded-2xl border-2 border-brand-300 dark:border-brand-700 p-6 shadow-lg">
          <div className="flex items-start justify-between mb-4">
            <div className="flex items-center gap-3">
              <div className="flex items-center justify-center w-10 h-10 rounded-full bg-brand-500 text-white">
                <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M10 5V10L13.3333 11.6667M18.3333 10C18.3333 14.6024 14.6024 18.3333 10 18.3333C5.39763 18.3333 1.66667 14.6024 1.66667 10C1.66667 5.39763 5.39763 1.66667 10 1.66667C14.6024 1.66667 18.3333 5.39763 18.3333 10Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
              </div>
              <div>
                <h2 className="text-lg font-semibold text-gray-900 dark:text-white">
                  AI Task Assignment - Review & Approve
                </h2>
                <p className="text-xs text-gray-500 dark:text-gray-400">
                  {formatTimestamp(activePrompt.timestamp)}
                </p>
              </div>
            </div>
            <span className="px-3 py-1 text-xs font-semibold rounded-full bg-orange-100 text-orange-700 dark:bg-orange-900/30 dark:text-orange-400">
              Pending Review
            </span>
          </div>

          <p className="text-gray-900 dark:text-white text-base leading-relaxed mb-6 p-4 bg-white/50 dark:bg-gray-800/50 rounded-lg">
            {activePrompt.text}
          </p>

          <div className="mb-6">
            <h3 className="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-3 flex items-center gap-2">
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M14 4.66667L6 12.6667L2 8.66667" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
              AI-Generated Task Assignments ({activePrompt.tasks?.length || 0} tasks)
            </h3>
            <div className="space-y-3">
              {activePrompt.tasks?.map((task: Task) => {
                const member = getTeamMemberById(task.assignedTo || "");
                return (
                  <div
                    key={task.id}
                    className="flex flex-col gap-3 p-4 rounded-lg border bg-white dark:bg-gray-800 border-gray-200 dark:border-gray-700 hover:border-brand-300 dark:hover:border-brand-700 transition-all"
                  >
                    <div className="flex items-start gap-3">
                      <button
                        className={`flex items-center justify-center w-5 h-5 rounded border-2 transition-all flex-shrink-0 mt-0.5 ${task.completed
                            ? "bg-brand-500 border-brand-500"
                            : "border-gray-300 dark:border-gray-600 hover:border-brand-400"
                          }`}
                        onClick={() => handleToggleActiveTask(task.id)}
                      >
                        {task.completed && (
                          <svg width="12" height="12" viewBox="0 0 12 12" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <path d="M10 3L4.5 8.5L2 6" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                          </svg>
                        )}
                      </button>
                      <div className="flex-1 min-w-0">
                        <span className={`text-sm font-medium block ${task.completed ? "line-through text-gray-500 dark:text-gray-500" : "text-gray-900 dark:text-white"}`}>
                          {task.title}
                        </span>
                        {task.aiReasoning && (
                          <p className="text-xs text-gray-600 dark:text-gray-400 mt-2 p-2 bg-blue-50 dark:bg-blue-900/20 rounded border border-blue-200 dark:border-blue-800">
                            <span className="font-semibold text-blue-700 dark:text-blue-300">AI Reasoning:</span> {task.aiReasoning}
                          </p>
                        )}
                        {task.requiredSkills && task.requiredSkills.length > 0 && (
                          <div className="flex flex-wrap gap-1 mt-2">
                            {task.requiredSkills.map((skill, idx) => (
                              <span key={idx} className="px-2 py-0.5 text-xs bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 rounded">
                                {skill}
                              </span>
                            ))}
                          </div>
                        )}
                      </div>
                      <div className="flex items-center gap-2 flex-shrink-0">
                        <span className={`px-2 py-1 text-xs font-medium rounded ${getPriorityColor(task.priority)}`}>
                          {task.priority}
                        </span>
                        {member && (
                          <div className="flex items-center gap-2">
                            <Image
                              src={member.avatar}
                              alt={member.name}
                              width={24}
                              height={24}
                              className="rounded-full"
                            />
                            <span className="text-xs text-gray-600 dark:text-gray-400 hidden sm:block">
                              {member.name}
                            </span>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          <div className="flex items-center justify-end gap-3">
            <button
              onClick={handleRejectAssignment}
              disabled={isProcessing}
              className="px-4 py-2 text-sm font-medium text-red-700 dark:text-red-400 hover:bg-red-50 dark:hover:bg-red-900/20 rounded-lg transition-colors disabled:opacity-50"
            >
              Reject
            </button>
            <button
              onClick={handleRetryAssignment}
              disabled={isProcessing}
              className="px-4 py-2 text-sm font-medium text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 rounded-lg transition-colors disabled:opacity-50"
            >
              Retry
            </button>
            <button
              onClick={handleAcceptAssignment}
              disabled={isProcessing}
              className="px-6 py-2 text-sm font-semibold text-white bg-brand-500 hover:bg-brand-600 rounded-lg transition-colors shadow-lg shadow-brand-500/30 flex items-center gap-2 disabled:opacity-50"
            >
              {isProcessing ? (
                <>
                  <svg className="animate-spin h-4 w-4" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Processing...
                </>
              ) : (
                <>
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M13.3333 4L6 11.3333L2.66667 8" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                  </svg>
                  Accept Assignment
                </>
              )}
            </button>
          </div>
        </div>
      )}

      {/* Prompt History Section */}
      <div className="flex-1 overflow-y-auto">
        <div className="bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 p-6 h-full">
          <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-6 flex items-center gap-2">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M10 18.3333C14.6024 18.3333 18.3333 14.6024 18.3333 10C18.3333 5.39763 14.6024 1.66667 10 1.66667C5.39763 1.66667 1.66667 5.39763 1.66667 10C1.66667 14.6024 5.39763 18.3333 10 18.3333Z" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" className="text-gray-400" />
              <path d="M10 5V10L13.3333 11.6667" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" className="text-gray-400" />
            </svg>
            Prompt History
          </h2>

          <div className="space-y-4">
            {filteredPrompts.length === 0 ? (
              <div className="text-center py-12">
                <svg className="mx-auto h-12 w-12 text-gray-400 dark:text-gray-600" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
                <h3 className="mt-2 text-sm font-medium text-gray-900 dark:text-white">
                  {searchQuery ? "No matching prompts found" : "No prompts yet"}
                </h3>
                <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                  {searchQuery
                    ? `No prompts match "${searchQuery}". Try a different search term.`
                    : "Get started by creating your first prompt below."}
                </p>
              </div>
            ) : (
              filteredPrompts.map((prompt) => {
                const completedTasks = prompt.tasks?.filter((t) => t.completed).length || 0;
                const totalTasks = prompt.tasks?.length || 0;
                const progress = totalTasks > 0 ? (completedTasks / totalTasks) * 100 : 0;

                return (
                  <div
                    key={prompt.id}
                    className="p-5 rounded-xl bg-gray-50 dark:bg-gray-800 border border-gray-200 dark:border-gray-700 hover:border-brand-300 dark:hover:border-brand-700 transition-all hover:shadow-md"
                  >
                    <div className="flex items-start justify-between mb-3">
                      <div className="flex items-center gap-3">
                        <span className="text-xs text-gray-500 dark:text-gray-400">
                          {formatTimestamp(prompt.timestamp)}
                        </span>
                        <span className={`px-2 py-1 text-xs font-semibold rounded-full ${prompt.status === 'approved'
                            ? 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400'
                            : 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400'
                          }`}>
                          {prompt.status}
                        </span>
                      </div>
                      <div className="flex items-center gap-3">
                        <div className="text-xs font-medium text-gray-600 dark:text-gray-400">
                          {completedTasks}/{totalTasks} completed
                        </div>
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            handleDeletePrompt(prompt.id);
                          }}
                          className="p-1.5 rounded-lg text-gray-400 hover:text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20 transition-colors"
                          title="Delete prompt"
                        >
                          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <path d="M2 4H14M12.6667 4V13.3333C12.6667 14 12 14.6667 11.3333 14.6667H4.66667C4 14.6667 3.33333 14 3.33333 13.3333V4M5.33333 4V2.66667C5.33333 2 6 1.33333 6.66667 1.33333H9.33333C10 1.33333 10.6667 2 10.6667 2.66667V4M6.66667 7.33333V11.3333M9.33333 7.33333V11.3333" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"/>
                          </svg>
                        </button>
                      </div>
                    </div>

                    <p className="text-gray-900 dark:text-white text-sm font-medium leading-relaxed mb-4">
                      {prompt.text}
                    </p>

                    {/* Progress Bar */}
                    <div className="mb-4">
                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
                        <div
                          className="bg-gradient-to-r from-brand-500 to-brand-600 h-2 rounded-full transition-all duration-300"
                          style={{ width: `${progress}%` }}
                        ></div>
                      </div>
                    </div>

                    {/* Task List */}
                    <div className="space-y-2">
                      {prompt.tasks?.map((task) => {
                        const member = getTeamMemberById(task.assignedTo || "");
                        return (
                          <div
                            key={task.id}
                            className={`flex items-center gap-3 p-2 rounded-lg cursor-pointer transition-all ${task.completed
                                ? "bg-green-50 dark:bg-green-900/10"
                                : "bg-white dark:bg-gray-900/50 hover:bg-gray-100 dark:hover:bg-gray-900"
                              }`}
                            onClick={() => handleToggleTask(prompt.id, task.id)}
                          >
                            <button
                              className={`flex items-center justify-center w-4 h-4 rounded border-2 transition-all ${task.completed
                                  ? "bg-brand-500 border-brand-500"
                                  : "border-gray-300 dark:border-gray-600 hover:border-brand-400"
                                }`}
                              onClick={(e) => {
                                e.stopPropagation();
                                handleToggleTask(prompt.id, task.id);
                              }}
                            >
                              {task.completed && (
                                <svg width="10" height="10" viewBox="0 0 10 10" fill="none" xmlns="http://www.w3.org/2000/svg">
                                  <path d="M8.33333 2.5L3.75 7.08333L1.66667 5" stroke="white" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" />
                                </svg>
                              )}
                            </button>
                            <span
                              className={`text-xs flex-1 ${task.completed
                                  ? "line-through text-gray-500 dark:text-gray-500"
                                  : "text-gray-700 dark:text-gray-300"
                                }`}
                            >
                              {task.title}
                            </span>
                            {member && (
                              <div className="flex items-center gap-1">
                                <Image
                                  src={member.avatar}
                                  alt={member.name}
                                  width={20}
                                  height={20}
                                  className="rounded-full"
                                />
                              </div>
                            )}
                          </div>
                        );
                      })}
                    </div>
                  </div>
                );
              })
            )}
            <div ref={historyEndRef} />
          </div>
        </div>
      </div>

      {/* Prompt Input Section */}
      <div className="bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 p-6 shadow-lg">
        <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center gap-2">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M17.5 2.5L8.75 11.25M17.5 2.5L12.5 17.5L8.75 11.25M17.5 2.5L2.5 7.5L8.75 11.25" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" className="text-brand-500" />
          </svg>
          Create New Prompt (AI-Powered)
        </h3>
        <form onSubmit={handleSendPrompt}>
          <div className="relative">
            <textarea
              value={promptText}
              onChange={(e) => setPromptText(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Describe your project requirements and AI will break it down into tasks and assign them to your team..."
              className="w-full min-h-[100px] p-4 pr-14 rounded-lg border border-gray-200 dark:border-gray-800 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white placeholder:text-gray-400 dark:placeholder:text-gray-500 focus:border-brand-300 dark:focus:border-brand-700 focus:outline-none focus:ring-3 focus:ring-brand-500/10 resize-none"
              rows={3}
              disabled={isProcessing}
            />
            <button
              type="submit"
              disabled={!promptText.trim() || isProcessing}
              className="absolute bottom-4 right-4 inline-flex items-center justify-center w-10 h-10 rounded-lg bg-brand-500 hover:bg-brand-600 disabled:bg-gray-300 dark:disabled:bg-gray-700 disabled:cursor-not-allowed text-white transition-colors shadow-lg shadow-brand-500/30"
            >
              {isProcessing ? (
                <svg className="animate-spin h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
              ) : (
                <svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path d="M17.5 2.5L8.75 11.25M17.5 2.5L12.5 17.5L8.75 11.25M17.5 2.5L2.5 7.5L8.75 11.25" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
              )}
            </button>
          </div>
          <div className="mt-3 flex items-center justify-between">
            <p className="text-xs text-gray-500 dark:text-gray-400">
              Press{" "}
              <kbd className="px-2 py-1 text-xs font-semibold text-gray-800 bg-gray-100 border border-gray-200 rounded-lg dark:bg-gray-600 dark:text-gray-100 dark:border-gray-500">
                Ctrl
              </kbd>{" "}
              +{" "}
              <kbd className="px-2 py-1 text-xs font-semibold text-gray-800 bg-gray-100 border border-gray-200 rounded-lg dark:bg-gray-600 dark:text-gray-100 dark:border-gray-500">
                Enter
              </kbd>{" "}
              to generate AI-powered task assignments
            </p>
            <span className="text-xs text-gray-500 dark:text-gray-400">
              {promptText.length} characters
            </span>
          </div>
        </form>
      </div>
    </div>
  );
}
