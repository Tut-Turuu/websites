from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Owner, OwnerType

owners_bp = Blueprint('owners', __name__, url_prefix='/owners')

@owners_bp.route('/')
def list():
    """Список всех владельцев"""
    items = Owner.query.order_by(Owner.id).all()
    return render_template('list_owners.html', 
                         items=items, 
                         title='Owners',
                         create_url='owners.create',
                         edit_url='owners.edit',
                         delete_url='owners.delete')

@owners_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание нового владельца"""
    owner_types = OwnerType.query.order_by(OwnerType.name).all()
    
    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        middle_name = request.form.get('middle_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        owner_type_id = request.form.get('owner_type_id', '').strip()
        
        # Валидация
        errors = []
        if not first_name:
            errors.append('First name is required')
        if not last_name:
            errors.append('Last name is required')
        if not owner_type_id or not owner_type_id.isdigit():
            errors.append('Owner type is required')
        
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('create_owner.html', 
                                 title='Create Owner', 
                                 owner_types=owner_types,
                                 first_name=first_name,
                                 middle_name=middle_name,
                                 last_name=last_name,
                                 selected_type=owner_type_id)
        
        # Проверка, что тип владельца существует
        owner_type = OwnerType.query.get(int(owner_type_id))
        if not owner_type:
            flash('Invalid owner type!', 'danger')
            return render_template('create_owner.html', 
                                 title='Create Owner',
                                 owner_types=owner_types,
                                 first_name=first_name,
                                 middle_name=middle_name,
                                 last_name=last_name)
        
        new_item = Owner(
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            owner_type_id=int(owner_type_id)
        )
        db.session.add(new_item)
        db.session.commit()
        
        flash(f'Owner "{first_name} {last_name}" created successfully!', 'success')
        return redirect(url_for('owners.list'))
    
    return render_template('create_owner.html', 
                         title='Create Owner',
                         owner_types=owner_types,
                         first_name='',
                         middle_name='',
                         last_name='',
                         selected_type='')

@owners_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование владельца"""
    item = Owner.query.get_or_404(id)
    owner_types = OwnerType.query.order_by(OwnerType.name).all()
    
    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        middle_name = request.form.get('middle_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        owner_type_id = request.form.get('owner_type_id', '').strip()
        
        # Валидация
        errors = []
        if not first_name:
            errors.append('First name is required')
        if not last_name:
            errors.append('Last name is required')
        if not owner_type_id or not owner_type_id.isdigit():
            errors.append('Owner type is required')
        
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('edit_owner.html', 
                                 item=item,
                                 title='Edit Owner',
                                 owner_types=owner_types,
                                 selected_type=owner_type_id)
        
        # Проверка, что тип владельца существует
        owner_type = OwnerType.query.get(int(owner_type_id))
        if not owner_type:
            flash('Invalid owner type!', 'danger')
            return render_template('edit_owner.html', 
                                 item=item,
                                 title='Edit Owner',
                                 owner_types=owner_types,
                                 selected_type=owner_type_id)
        
        item.first_name = first_name
        item.middle_name = middle_name
        item.last_name = last_name
        item.owner_type_id = int(owner_type_id)
        db.session.commit()
        
        flash(f'Owner "{first_name} {last_name}" updated successfully!', 'success')
        return redirect(url_for('owners.list'))
    
    return render_template('edit_owner.html', 
                         item=item,
                         title='Edit Owner',
                         owner_types=owner_types,
                         selected_type=item.owner_type_id)

@owners_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление владельца"""
    item = Owner.query.get_or_404(id)
    name = f"{item.first_name} {item.last_name}"
    
    try:
        db.session.delete(item)
        db.session.commit()
        flash(f'Owner "{name}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete "{name}" because it is used by existing sites!', 'danger')
    
    return redirect(url_for('owners.list'))