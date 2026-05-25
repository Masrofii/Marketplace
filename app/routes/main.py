from flask import Blueprint, render_template, request
from app.models import Item

main = Blueprint('main', __name__)


@main.route('/')
def index():
    search   = request.args.get('q', '')
    category = request.args.get('category', '')
    query    = Item.query.filter_by(sold=False)
    if search:
        query = query.filter(
            (Item.title.ilike(f'%{search}%')) |
            (Item.description.ilike(f'%{search}%'))
        )
    if category:
        query = query.filter_by(category=category)
    items = query.order_by(Item.created_at.desc()).all()
    return render_template('index.html', items=items, search=search, category=category)
