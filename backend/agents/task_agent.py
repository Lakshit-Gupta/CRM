"""
LangGraph-based Agentic AI System for Task Decomposition and Assignment

This module implements an agentic AI system that:
1. Accepts a user prompt
2. Queries the team member database
3. Breaks down the prompt into subtasks
4. Assigns tasks to team members based on their metadata
5. Provides reasoning for each assignment
"""

import os
import json
from typing import TypedDict, List, Dict, Any, Annotated
from datetime import datetime
import operator

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, END

from .tools import TeamMemberQueryTool


class AgentState(TypedDict):
    """State for the agent graph"""
    messages: Annotated[List, operator.add]
    user_prompt: str
    team_members: List[Dict[str, Any]]
    subtasks: List[Dict[str, Any]]
    assignments: List[Dict[str, Any]]
    error: str | None


class TaskDecompositionAgent:
    """
    Agentic AI system for decomposing prompts into tasks and assigning them to team members
    """
    
    def __init__(self, api_key: str = None):
        """Initialize the agent with OpenAI API key"""
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model="gpt-4-turbo-preview",
            temperature=0.7,
            api_key=self.api_key
        )
        
        # Initialize tools
        self.team_query_tool = TeamMemberQueryTool()
        
        # Build the agent graph
        self.graph = self._build_graph()
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("query_team", self._query_team_node)
        workflow.add_node("decompose_tasks", self._decompose_tasks_node)
        workflow.add_node("assign_tasks", self._assign_tasks_node)
        
        # Define edges
        workflow.set_entry_point("query_team")
        workflow.add_edge("query_team", "decompose_tasks")
        workflow.add_edge("decompose_tasks", "assign_tasks")
        workflow.add_edge("assign_tasks", END)
        
        return workflow.compile()
    
    def _query_team_node(self, state: AgentState) -> AgentState:
        """Node 1: Query team member database"""
        try:
            # Query all team members
            team_members = self.team_query_tool._run(query_type='all')
            
            state['team_members'] = team_members
            state['messages'].append(
                AIMessage(content=f"Retrieved {len(team_members)} team members from database.")
            )
            
        except Exception as e:
            state['error'] = f"Error querying team members: {str(e)}"
            state['team_members'] = []
        
        return state
    
    def _decompose_tasks_node(self, state: AgentState) -> AgentState:
        """Node 2: Decompose user prompt into subtasks"""
        try:
            prompt = ChatPromptTemplate.from_messages([
                SystemMessage(content="""You are an expert project manager AI. Your job is to break down user requests into clear, actionable subtasks.

For each subtask, you should:
1. Create a clear, specific title
2. Identify required skills
3. Estimate priority (high, medium, low)
4. Estimate hours needed

Return your response as a JSON array of tasks with this structure:
[
  {
    "title": "Task description",
    "required_skills": ["skill1", "skill2"],
    "priority": "high|medium|low",
    "estimated_hours": 8.0
  }
]

Be specific and actionable. Break complex requests into 3-7 subtasks."""),
                HumanMessage(content=f"User request: {state['user_prompt']}\n\nBreak this down into subtasks:")
            ])
            
            response = self.llm.invoke(prompt.format_messages())
            
            # Parse the JSON response
            content = response.content.strip()
            # Extract JSON from markdown code blocks if present
            if '```json' in content:
                content = content.split('```json')[1].split('```')[0].strip()
            elif '```' in content:
                content = content.split('```')[1].split('```')[0].strip()
            
            subtasks = json.loads(content)
            
            state['subtasks'] = subtasks
            state['messages'].append(
                AIMessage(content=f"Decomposed prompt into {len(subtasks)} subtasks.")
            )
            
        except Exception as e:
            state['error'] = f"Error decomposing tasks: {str(e)}"
            state['subtasks'] = []
        
        return state
    
    def _assign_tasks_node(self, state: AgentState) -> AgentState:
        """Node 3: Assign tasks to team members with reasoning"""
        try:
            team_members = state['team_members']
            subtasks = state['subtasks']
            
            if not team_members or not subtasks:
                state['error'] = "Missing team members or subtasks"
                return state
            
            # Create a detailed team summary for the LLM
            team_summary = "\n".join([
                f"- {m['name']} ({m['role']}): Skills: {', '.join(m['skills'])}, "
                f"Workload: {m['workload_score']:.1f}/100, "
                f"Performance: {m['performance_score']:.1f}/100, "
                f"Active tasks: {m['active_tasks_count']}, "
                f"Availability: {m['availability']}"
                for m in team_members
            ])
            
            assignments = []
            
            for idx, task in enumerate(subtasks):
                prompt = ChatPromptTemplate.from_messages([
                    SystemMessage(content=f"""You are an expert task assignment AI. Your job is to assign tasks to the best team member based on:
1. **PRIORITY: Prefer team members with 0 active tasks** (avoid assigning to people who already have tasks)
2. Required skills match
3. Current workload (lower is better)
4. Performance score (higher is better)
5. Role relevance

IMPORTANT: If a team member already has active tasks (active_tasks_count > 0), only assign to them if NO other suitable member is available with 0 tasks.

Available team members:
{team_summary}

Respond with a JSON object:
{{
  "assigned_to": "member_id",
  "member_name": "member_name",
  "confidence": 0.85,
  "reasoning": "Detailed explanation of why this member is the best choice, mentioning their current task load"
}}"""),
                    HumanMessage(content=f"""Task to assign:
Title: {task['title']}
Required skills: {', '.join(task['required_skills'])}
Priority: {task['priority']}
Estimated hours: {task['estimated_hours']}

Who should be assigned this task and why?""")
                ])
                
                response = self.llm.invoke(prompt.format_messages())
                
                # Parse the JSON response
                content = response.content.strip()
                if '```json' in content:
                    content = content.split('```json')[1].split('```')[0].strip()
                elif '```' in content:
                    content = content.split('```')[1].split('```')[0].strip()
                
                assignment = json.loads(content)
                
                # Combine task and assignment info
                full_assignment = {
                    **task,
                    'assigned_to': assignment['assigned_to'],
                    'member_name': assignment['member_name'],
                    'confidence': assignment['confidence'],
                    'reasoning': assignment['reasoning']
                }
                
                assignments.append(full_assignment)
            
            state['assignments'] = assignments
            state['messages'].append(
                AIMessage(content=f"Successfully assigned {len(assignments)} tasks to team members.")
            )
            
        except Exception as e:
            state['error'] = f"Error assigning tasks: {str(e)}"
            state['assignments'] = []
        
        return state
    
    def process_prompt(self, user_prompt: str) -> Dict[str, Any]:
        """
        Process a user prompt and return task assignments
        
        Args:
            user_prompt: The user's request/prompt
            
        Returns:
            Dictionary containing:
            - success: bool
            - assignments: List of task assignments with reasoning
            - error: Error message if any
        """
        initial_state = {
            'messages': [HumanMessage(content=user_prompt)],
            'user_prompt': user_prompt,
            'team_members': [],
            'subtasks': [],
            'assignments': [],
            'error': None
        }
        
        try:
            # Run the agent graph
            final_state = self.graph.invoke(initial_state)
            
            if final_state.get('error'):
                return {
                    'success': False,
                    'error': final_state['error'],
                    'assignments': []
                }
            
            return {
                'success': True,
                'assignments': final_state['assignments'],
                'team_members_queried': len(final_state['team_members']),
                'subtasks_created': len(final_state['subtasks'])
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'assignments': []
            }


# Singleton instance
_agent_instance = None

def get_agent() -> TaskDecompositionAgent:
    """Get or create the agent singleton"""
    global _agent_instance
    if _agent_instance is None:
        _agent_instance = TaskDecompositionAgent()
    return _agent_instance
