from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import OwnerType

owner_types_bp = Blueprint('owner_types', __name__, url_prefix='/owner-types')

@owner_types_bp.route('/')
def list():
    """Список всех типов владельцев"""
    items = OwnerType.query.order_by(OwnerType.id).all()
    return render_template('list.html', 
                         items=items, 
                         title='Owner Types',
                         columns=['id', 'name'],
                         create_url='owner_types.create',
                         edit_url='owner_types.edit',
                         delete_url='owner_types.delete')

@owner_types_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание нового типа владельца"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('create.html', title='Create Owner Type')
        
        # Проверка на дубликат
        existing = OwnerType.query.filter_by(name=name).first()
        if existing:
            flash(f'Owner type "{name}" already exists!', 'danger')
            return render_template('create.html', title='Create Owner Type')
        
        new_item = OwnerType(name=name)
        db.session.add(new_item)
        db.session.commit()
        
        flash(f'Owner type "{name}" created successfully!', 'success')
        return redirect(url_for('owner_types.list'))
    
    return render_template('create.html', title='Create Owner Type')

@owner_types_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование типа владельца"""
    item = OwnerType.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('edit.html', item=item, title='Edit Owner Type')
        
        # Проверка на дубликат (исключая текущий)
        existing = OwnerType.query.filter(OwnerType.name == name, OwnerType.id != id).first()
        if existing:
            flash(f'Owner type "{name}" already exists!', 'danger')
            return render_template('edit.html', item=item, title='Edit Owner Type')
        
        item.name = name
        db.session.commit()
        
        flash(f'Owner type "{name}" updated successfully!', 'success')
        return redirect(url_for('owner_types.list'))
    
    return render_template('edit.html', item=item, title='Edit Owner Type')

@owner_types_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление типа владельца"""
    item = OwnerType.query.get_or_404(id)
    name = item.name
    
    try:
        db.session.delete(item)
        db.session.commit()
        flash(f'Owner type "{name}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete "{name}" because it is used by existing owners!', 'danger')
    
    return redirect(url_for('owner_types.list'))