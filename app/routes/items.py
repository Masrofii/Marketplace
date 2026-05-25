from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models import Item, Order
from app.helpers import upload_image

items_bp = Blueprint('items', __name__)


@items_bp.route('/item/<int:item_id>')
def detail(item_id):
    item = Item.query.get_or_404(item_id)
    pending_order = None
    if session.get('user_id') and session['user_id'] != item.user_id:
        pending_order = Order.query.filter_by(
            item_id=item_id,
            buyer_id=session['user_id'],
            status=Order.PENDING
        ).first()
    return render_template('item_detail.html', item=item, pending_order=pending_order)



@items_bp.route('/new', methods=['GET', 'POST'])
def new():
    if 'user_id' not in session:
        flash('Login first.', 'error')
        return redirect(url_for('auth.login'))
    if request.method == 'POST':
        image_url = upload_image(request.files.get('image'))
        item = Item(
            user_id     = session['user_id'],
            title       = request.form['title'],
            description = request.form['description'],
            price       = request.form['price'],
            category    = request.form['category'],
            image_url   = image_url
        )
        db.session.add(item)
        db.session.commit()
        flash('Item posted!', 'success')
        return redirect(url_for('main.index'))
    return render_template('new_item.html')


@items_bp.route('/item/<int:item_id>/sold', methods=['POST'])
def mark_sold(item_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    item = Item.query.get_or_404(item_id)
    if item.user_id == session['user_id']:
        item.sold = True
        db.session.commit()
        flash('Marked as sold!', 'success')
    return redirect(url_for('main.index'))


@items_bp.route('/my-listings')
def my_listings():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    items = Item.query.filter_by(
        user_id=session['user_id']
    ).order_by(Item.created_at.desc()).all()
    return render_template('my_listings.html', items=items)
