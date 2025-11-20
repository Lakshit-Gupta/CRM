from extensions import db
from datetime import datetime

class TeamMember(db.Model):
    __tablename__ = 'team_members'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(100), nullable=False)
    avatar = db.Column(db.String(255), default='/images/user/user-01.jpg')
    status = db.Column(db.String(20), default='offline')  # online, offline, busy
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship with tasks
    tasks = db.relationship('Task', backref='assignee', lazy=True, foreign_keys='Task.assigned_to')
    
    # Future AI fields (for auto-assignment algorithm)
    skills = db.Column(db.JSON, default=list)  # List of skills
    workload_score = db.Column(db.Float, default=0.0)  # Current workload (0-100)
    performance_score = db.Column(db.Float, default=100.0)  # Performance metric
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'role': self.role,
            'avatar': self.avatar,
            'status': self.status,
            'skills': self.skills or [],
            'workload_score': self.workload_score,
            'performance_score': self.performance_score,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<TeamMember {self.name}>'
