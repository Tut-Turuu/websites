from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Encoding

encodings_bp = Blueprint('encodings', __name__, url_prefix='/encodings')

@encodings_bp.route('/')
def list():
    """Список всех кодировок"""
    items = Encoding.query.order_by(Encoding.id).all()
    return render_template('list.html', 
                         items=items, 
                         title='Encodings',
                         columns=['id', 'name'],
                         create_url='encodings.create',
                         edit_url='encodings.edit',
                         delete_url='encodings.delete')

@encodings_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание новой кодировки"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('create.html', title='Create Encoding')
        
        # Проверка на дубликат
        existing = Encoding.query.filter_by(name=name).first()
        if existing:
            flash(f'Encoding "{name}" already exists!', 'danger')
            return render_template('create.html', title='Create Encoding')
        
        new_item = Encoding(name=name)
        db.session.add(new_item)
        db.session.commit()
        
        flash(f'Encoding "{name}" created successfully!', 'success')
        return redirect(url_for('encodings.list'))
    
    return render_template('create.html', title='Create Encoding')

@encodings_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование кодировки"""
    item = Encoding.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('edit.html', item=item, title='Edit Encoding')
        
        # Проверка на дубликат (исключая текущий)
        existing = Encoding.query.filter(Encoding.name == name, Encoding.id != id).first()
        if existing:
            flash(f'Encoding "{name}" already exists!', 'danger')
            return render_template('edit.html', item=item, title='Edit Encoding')
        
        item.name = name
        db.session.commit()
        
        flash(f'Encoding "{name}" updated successfully!', 'success')
        return redirect(url_for('encodings.list'))
    
    return render_template('edit.html', item=item, title='Edit Encoding')

@encodings_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление кодировки"""
    item = Encoding.query.get_or_404(id)
    name = item.name
    
    try:
        db.session.delete(item)
        db.session.commit()
        flash(f'Encoding "{name}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete "{name}" because it is used by existing sites!', 'danger')
    
    return redirect(url_for('encodings.list'))