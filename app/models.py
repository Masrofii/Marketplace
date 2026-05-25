from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id         = db.Column(db.Integer, primary_key=True)
    username   = db.Column(db.String(80), nullable=False)
    email      = db.Column(db.String(120), unique=True, nullable=False)
    password   = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    items      = db.relationship('Item',  backref='seller',  lazy=True, foreign_keys='Item.user_id')
    purchases  = db.relationship('Order', backref='buyer',   lazy=True, foreign_keys='Order.buyer_id')
    sales      = db.relationship('Order', backref='seller_user', lazy=True, foreign_keys='Order.seller_id')

    def __init__(self, username: str, email: str, password: str):
        self.username = username
        self.email    = email
        self.password = password


class Item(db.Model):
    __tablename__ = 'items'
    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title       = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    price       = db.Column(db.Numeric(10, 2), nullable=False)
    category    = db.Column(db.String(50), default='Other')
    image_url   = db.Column(db.String(500))
    sold        = db.Column(db.Boolean, default=False)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    orders = db.relationship('Order', backref='item', lazy=True)

    def __init__(self, user_id: int, title: str, price, description: str = '',
                 category: str = 'Other', image_url: str = None, sold: bool = False):
        self.user_id     = user_id
        self.title       = title
        self.description = description
        self.price       = price
        self.category    = category
        self.image_url   = image_url
        self.sold        = sold


class Order(db.Model):
    __tablename__ = 'orders'

    # Status constants
    PENDING   = 'pending'
    ACCEPTED  = 'accepted'
    REJECTED  = 'rejected'
    COMPLETED = 'completed'

    id         = db.Column(db.Integer, primary_key=True)
    item_id    = db.Column(db.Integer, db.ForeignKey('items.id'),  nullable=False)
    buyer_id   = db.Column(db.Integer, db.ForeignKey('users.id'),  nullable=False)
    seller_id  = db.Column(db.Integer, db.ForeignKey('users.id'),  nullable=False)
    status     = db.Column(db.String(20), nullable=False, default='pending')
    message    = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __init__(self, item_id: int, buyer_id: int, seller_id: int, message: str = ''):
        self.item_id   = item_id
        self.buyer_id  = buyer_id
        self.seller_id = seller_id
        self.message   = message
        self.status    = Order.PENDING
