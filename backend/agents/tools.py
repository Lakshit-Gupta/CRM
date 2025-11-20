"""
LangChain Tool for Querying Team Member Database
"""

from typing import List, Dict, Any
from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from models.team_member import TeamMember


class TeamMemberQueryInput(BaseModel):
    """Input schema for team member query tool"""
    query_type: str = Field(description="Type of query: 'all', 'by_id', 'by_skill', 'available'")
    filters: Dict[str, Any] = Field(default_factory=dict, description="Optional filters for the query")


class TeamMemberQueryTool(BaseTool):
    """Tool for querying team member information from the database"""
    
    name: str = "query_team_members"
    description: str = """
    Query the team member database to get information about team members.
    Use this tool to find team members based on their skills, availability, workload, and performance metrics.
    
    Query types:
    - 'all': Get all team members
    - 'by_id': Get a specific team member by ID (requires 'member_id' in filters)
    - 'by_skill': Get team members with specific skills (requires 'skills' list in filters)
    - 'available': Get team members with low workload
    
    Returns detailed information including:
    - Name, role, and current status
    - Skills and expertise areas
    - Workload score (0-100, lower is better)
    - Performance score (0-100, higher is better)
    - Current number of active tasks
    """
    args_schema: type[BaseModel] = TeamMemberQueryInput
    
    def _run(self, query_type: str, filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Execute the team member query"""
        filters = filters or {}
        
        if query_type == 'all':
            members = TeamMember.query.all()
            return [self._format_member(m) for m in members]
        
        elif query_type == 'by_id':
            member_id = filters.get('member_id')
            if not member_id:
                return [{"error": "member_id required for by_id query"}]
            member = TeamMember.query.get(member_id)
            return [self._format_member(member)] if member else []
        
        elif query_type == 'by_skill':
            required_skills = filters.get('skills', [])
            if not required_skills:
                return [{"error": "skills list required for by_skill query"}]
            
            members = TeamMember.query.all()
            matching_members = []
            for member in members:
                member_skills = member.skills or []
                # Check if member has any of the required skills
                if any(skill.lower() in [s.lower() for s in member_skills] for skill in required_skills):
                    matching_members.append(self._format_member(member))
            return matching_members
        
        elif query_type == 'available':
            # Get members with workload score < 50
            max_workload = filters.get('max_workload', 50.0)
            members = TeamMember.query.filter(TeamMember.workload_score < max_workload).all()
            return [self._format_member(m) for m in members]
        
        else:
            return [{"error": f"Unknown query type: {query_type}"}]
    
    def _format_member(self, member: TeamMember) -> Dict[str, Any]:
        """Format team member data for the LLM"""
        active_tasks = len([task for task in member.tasks if not task.completed])
        
        return {
            'id': member.id,
            'name': member.name,
            'role': member.role,
            'status': member.status,
            'skills': member.skills or [],
            'workload_score': member.workload_score,
            'performance_score': member.performance_score,
            'active_tasks_count': active_tasks,
            'availability': 'high' if member.workload_score < 30 else 'medium' if member.workload_score < 70 else 'low'
        }
    
    async def _arun(self, query_type: str, filters: Dict[str, Any] = None):
        """Async version (not implemented)"""
        raise NotImplementedError("Async not supported")
