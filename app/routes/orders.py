from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models import Item, Order

orders_bp = Blueprint('orders', __name__, url_prefix='/orders')


def _login_required():
    """Return redirect if not logged in, else None."""
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    return None



@orders_bp.route('/place/<int:item_id>', methods=['POST'])
def place(item_id):
    redir = _login_required()
    if redir:
        return redir

    item = Item.query.get_or_404(item_id)
    buyer_id = session['user_id']

    if item.user_id == buyer_id:
        flash("You can't buy your own item.", 'error')
        return redirect(url_for('items.detail', item_id=item_id))

    if item.sold:
        flash('This item is already sold.', 'error')
        return redirect(url_for('items.detail', item_id=item_id))

    existing = Order.query.filter_by(
        item_id=item_id, buyer_id=buyer_id, status=Order.PENDING
    ).first()
    if existing:
        flash('You already have a pending request for this item.', 'error')
        return redirect(url_for('items.detail', item_id=item_id))

    order = Order(
        item_id   = item_id,
        buyer_id  = buyer_id,
        seller_id = item.user_id,
        message   = request.form.get('message', '').strip()
    )
    db.session.add(order)
    db.session.commit()
    flash('Purchase request sent! The seller will review it shortly.', 'success')
    return redirect(url_for('items.detail', item_id=item_id))



@orders_bp.route('/<int:order_id>/accept', methods=['POST'])
def accept(order_id):
    redir = _login_required()
    if redir:
        return redir

    order = Order.query.get_or_404(order_id)
    if order.seller_id != session['user_id']:
        flash('Unauthorized.', 'error')
        return redirect(url_for('orders.my_sales'))

    if order.status != Order.PENDING:
        flash('Order is no longer pending.', 'error')
        return redirect(url_for('orders.my_sales'))

    order.status = Order.ACCEPTED
    db.session.commit()
    flash('Order accepted! Reach out to the buyer to arrange the handover.', 'success')
    return redirect(url_for('orders.my_sales'))



@orders_bp.route('/<int:order_id>/reject', methods=['POST'])
def reject(order_id):
    redir = _login_required()
    if redir:
        return redir

    order = Order.query.get_or_404(order_id)
    if order.seller_id != session['user_id']:
        flash('Unauthorized.', 'error')
        return redirect(url_for('orders.my_sales'))

    if order.status != Order.PENDING:
        flash('Order is no longer pending.', 'error')
        return redirect(url_for('orders.my_sales'))

    order.status = Order.REJECTED
    db.session.commit()
    flash('Order rejected.', 'success')
    return redirect(url_for('orders.my_sales'))



@orders_bp.route('/<int:order_id>/complete', methods=['POST'])
def complete(order_id):
    redir = _login_required()
    if redir:
        return redir

    order = Order.query.get_or_404(order_id)
    if order.seller_id != session['user_id']:
        flash('Unauthorized.', 'error')
        return redirect(url_for('orders.my_sales'))

    if order.status != Order.ACCEPTED:
        flash('You can only complete an accepted order.', 'error')
        return redirect(url_for('orders.my_sales'))

    order.status     = Order.COMPLETED
    order.item.sold  = True
    Order.query.filter(
        Order.item_id == order.item_id,
        Order.id      != order.id,
        Order.status.in_([Order.PENDING, Order.ACCEPTED])
    ).update({'status': Order.REJECTED}, synchronize_session=False)

    db.session.commit()
    flash('Order completed! The item is now marked as sold.', 'success')
    return redirect(url_for('orders.my_sales'))



@orders_bp.route('/purchases')
def my_purchases():
    redir = _login_required()
    if redir:
        return redir

    orders = Order.query.filter_by(
        buyer_id=session['user_id']
    ).order_by(Order.created_at.desc()).all()
    return render_template('orders/my_purchases.html', orders=orders)



@orders_bp.route('/sales')
def my_sales():
    redir = _login_required()
    if redir:
        return redir

    orders = Order.query.filter_by(
        seller_id=session['user_id']
    ).order_by(Order.created_at.desc()).all()
    return render_template('orders/my_sales.html', orders=orders)
