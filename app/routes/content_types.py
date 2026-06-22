from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import ContentType

content_types_bp = Blueprint('content_types', __name__, url_prefix='/content-types')

@content_types_bp.route('/')
def list():
    """Список всех content types"""
    items = ContentType.query.order_by(ContentType.id).all()
    return render_template('list.html', 
                         items=items, 
                         title='Content Types',
                         columns=['id', 'name'],
                         create_url='content_types.create',
                         edit_url='content_types.edit',
                         delete_url='content_types.delete')

@content_types_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание нового content type"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('create.html', title='Create Content Type')
        
        # Проверка на дубликат
        existing = ContentType.query.filter_by(name=name).first()
        if existing:
            flash(f'Content type "{name}" already exists!', 'danger')
            return render_template('create.html', title='Create Content Type')
        
        new_item = ContentType(name=name)
        db.session.add(new_item)
        db.session.commit()
        
        flash(f'Content type "{name}" created successfully!', 'success')
        return redirect(url_for('content_types.list'))
    
    return render_template('create.html', title='Create Content Type')

@content_types_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование существующего content type"""
    item = ContentType.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('edit.html', item=item, title='Edit Content Type')
        
        # Проверка на дубликат (исключая текущий)
        existing = ContentType.query.filter(ContentType.name == name, ContentType.id != id).first()
        if existing:
            flash(f'Content type "{name}" already exists!', 'danger')
            return render_template('edit.html', item=item, title='Edit Content Type')
        
        item.name = name
        db.session.commit()
        
        flash(f'Content type "{name}" updated successfully!', 'success')
        return redirect(url_for('content_types.list'))
    
    return render_template('edit.html', item=item, title='Edit Content Type')

@content_types_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление content type"""
    item = ContentType.query.get_or_404(id)
    name = item.name
    
    try:
        db.session.delete(item)
        db.session.commit()
        flash(f'Content type "{name}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete "{name}" because it is used by existing sites!', 'danger')
    
    return redirect(url_for('content_types.list'))