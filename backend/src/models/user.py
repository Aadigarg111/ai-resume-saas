from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from src.database.config import get_collection
from bson import ObjectId
import uuid

class User:
    def __init__(self, username=None, email=None, password=None, _id=None):
        self._id = _id or str(uuid.uuid4())
        self.username = username
        self.email = email
        self.password_hash = generate_password_hash(password) if password else None
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        
    def set_password(self, password):
        """Set password hash"""
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        """Check if provided password matches hash"""
        return check_password_hash(self.password_hash, password)
        
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            '_id': self._id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
        
    def save(self):
        """Save user to database"""
        users = get_collection('users')
        user_data = {
            '_id': self._id,
            'username': self.username,
            'email': self.email,
            'password_hash': self.password_hash,
            'created_at': self.created_at,
            'updated_at': datetime.utcnow()
        }
        result = users.update_one(
            {'_id': self._id},
            {'$set': user_data},
            upsert=True
        )
        return result
        
    @classmethod
    def find_by_email(cls, email):
        """Find user by email"""
        users = get_collection('users')
        user_data = users.find_one({'email': email})
        if user_data:
            user = cls()
            user._id = user_data['_id']
            user.username = user_data['username']
            user.email = user_data['email']
            user.password_hash = user_data['password_hash']
            user.created_at = user_data['created_at']
            user.updated_at = user_data.get('updated_at', user_data['created_at'])
            return user
        return None
        
    @classmethod
    def find_by_id(cls, user_id):
        """Find user by ID"""
        users = get_collection('users')
        user_data = users.find_one({'_id': user_id})
        if user_data:
            user = cls()
            user._id = user_data['_id']
            user.username = user_data['username']
            user.email = user_data['email']
            user.password_hash = user_data['password_hash']
            user.created_at = user_data['created_at']
            user.updated_at = user_data.get('updated_at', user_data['created_at'])
            return user
        return None
        
    @classmethod
    def find_all(cls):
        """Find all users"""
        users = get_collection('users')
        user_list = []
        for user_data in users.find():
            user = cls()
            user._id = user_data['_id']
            user.username = user_data['username']
            user.email = user_data['email']
            user.password_hash = user_data['password_hash']
            user.created_at = user_data['created_at']
            user.updated_at = user_data.get('updated_at', user_data['created_at'])
            user_list.append(user)
        return user_list