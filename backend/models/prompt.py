from extensions import db
from datetime import datetime

class Prompt(db.Model):
    __tablename__ = 'prompts'
    
    id = db.Column(db.String(50), primary_key=True)
    text = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship with tasks
    tasks = db.relationship('Task', backref='prompt', lazy=True, foreign_keys='Task.prompt_id')
    
    def to_dict(self, include_tasks=True):
        result = {
            'id': self.id,
            'text': self.text,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
        
        if include_tasks:
            result['tasks'] = [task.to_dict() for task in self.tasks]
        
        return result
    
    def __repr__(self):
        return f'<Prompt {self.id}>'


class TaskTemplate(db.Model):
    __tablename__ = 'task_templates'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255), nullable=False)
    assigned_to = db.Column(db.String(50), nullable=True)
    priority = db.Column(db.String(20), default='medium')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'assignedTo': self.assigned_to,
            'priority': self.priority
        }
    
    def __repr__(self):
        return f'<TaskTemplate {self.title}>'
