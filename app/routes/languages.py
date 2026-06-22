from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Language

languages_bp = Blueprint('languages', __name__, url_prefix='/languages')

@languages_bp.route('/')
def list():
    """Список всех языков"""
    items = Language.query.order_by(Language.id).all()
    return render_template('list.html', 
                         items=items, 
                         title='Languages',
                         columns=['id', 'name'],
                         create_url='languages.create',
                         edit_url='languages.edit',
                         delete_url='languages.delete')

@languages_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание нового языка"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('create.html', title='Create Language')
        
        # Проверка на дубликат
        existing = Language.query.filter_by(name=name).first()
        if existing:
            flash(f'Language "{name}" already exists!', 'danger')
            return render_template('create.html', title='Create Language')
        
        new_item = Language(name=name)
        db.session.add(new_item)
        db.session.commit()
        
        flash(f'Language "{name}" created successfully!', 'success')
        return redirect(url_for('languages.list'))
    
    return render_template('create.html', title='Create Language')

@languages_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование языка"""
    item = Language.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('edit.html', item=item, title='Edit Language')
        
        # Проверка на дубликат (исключая текущий)
        existing = Language.query.filter(Language.name == name, Language.id != id).first()
        if existing:
            flash(f'Language "{name}" already exists!', 'danger')
            return render_template('edit.html', item=item, title='Edit Language')
        
        item.name = name
        db.session.commit()
        
        flash(f'Language "{name}" updated successfully!', 'success')
        return redirect(url_for('languages.list'))
    
    return render_template('edit.html', item=item, title='Edit Language')

@languages_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление языка"""
    item = Language.query.get_or_404(id)
    name = item.name
    
    try:
        db.session.delete(item)
        db.session.commit()
        flash(f'Language "{name}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete "{name}" because it is used by existing sites!', 'danger')
    
    return redirect(url_for('languages.list'))