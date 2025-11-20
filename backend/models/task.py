from extensions import db
from datetime import datetime

class Task(db.Model):
    __tablename__ = 'tasks'
    
    id = db.Column(db.String(50), primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    assigned_to = db.Column(db.String(50), db.ForeignKey('team_members.id'), nullable=True)
    priority = db.Column(db.String(20), default='medium')  # low, medium, high
    completed = db.Column(db.Boolean, default=False)
    approved = db.Column(db.Boolean, default=False)
    prompt_id = db.Column(db.String(50), db.ForeignKey('prompts.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Future AI fields
    auto_assigned = db.Column(db.Boolean, default=False)  # Was this task auto-assigned by AI?
    estimated_hours = db.Column(db.Float, nullable=True)  # Estimated time to complete
    required_skills = db.Column(db.JSON, default=list)  # Skills needed for this task
    ai_reasoning = db.Column(db.Text, nullable=True)  # AI's explanation for assignment
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'assignedTo': self.assigned_to,
            'priority': self.priority,
            'completed': self.completed,
            'approved': self.approved,
            'promptId': self.prompt_id,
            'autoAssigned': self.auto_assigned,
            'estimatedHours': self.estimated_hours,
            'requiredSkills': self.required_skills or [],
            'aiReasoning': self.ai_reasoning,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<Task {self.title}>'
