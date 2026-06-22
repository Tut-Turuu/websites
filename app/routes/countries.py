from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Country

countries_bp = Blueprint('countries', __name__, url_prefix='/countries')

@countries_bp.route('/')
def list():
    """Список всех стран"""
    items = Country.query.order_by(Country.id).all()
    return render_template('list.html', 
                         items=items, 
                         title='Countries',
                         columns=['id', 'name'],
                         create_url='countries.create',
                         edit_url='countries.edit',
                         delete_url='countries.delete')

@countries_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание новой страны"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('create.html', title='Create Country')
        
        # Проверка на дубликат
        existing = Country.query.filter_by(name=name).first()
        if existing:
            flash(f'Country "{name}" already exists!', 'danger')
            return render_template('create.html', title='Create Country')
        
        new_item = Country(name=name)
        db.session.add(new_item)
        db.session.commit()
        
        flash(f'Country "{name}" created successfully!', 'success')
        return redirect(url_for('countries.list'))
    
    return render_template('create.html', title='Create Country')

@countries_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование страны"""
    item = Country.query.get_or_404(id)
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        
        if not name:
            flash('Name is required!', 'danger')
            return render_template('edit.html', item=item, title='Edit Country')
        
        # Проверка на дубликат (исключая текущий)
        existing = Country.query.filter(Country.name == name, Country.id != id).first()
        if existing:
            flash(f'Country "{name}" already exists!', 'danger')
            return render_template('edit.html', item=item, title='Edit Country')
        
        item.name = name
        db.session.commit()
        
        flash(f'Country "{name}" updated successfully!', 'success')
        return redirect(url_for('countries.list'))
    
    return render_template('edit.html', item=item, title='Edit Country')

@countries_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление страны"""
    item = Country.query.get_or_404(id)
    name = item.name
    
    try:
        db.session.delete(item)
        db.session.commit()
        flash(f'Country "{name}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete "{name}" because it is used by existing sites!', 'danger')
    
    return redirect(url_for('countries.list'))