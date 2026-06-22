from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Site, Encoding, Country, ContentType, Language, Owner
from app.models import SiteToContentType, SiteToLanguage, SiteToOwner
from datetime import datetime

sites_bp = Blueprint('sites', __name__, url_prefix='/sites')

@ sites_bp.route('/')
def list():
    """Список всех сайтов"""
    items = Site.query.order_by(Site.id).all()
    return render_template('list_sites.html', 
                         items=items, 
                         title='Sites',
                         create_url='sites.create',
                         edit_url='sites.edit',
                         delete_url='sites.delete')

@ sites_bp.route('/create', methods=['GET', 'POST'])
def create():
    """Создание нового сайта"""
    encodings = Encoding.query.order_by(Encoding.name).all()
    countries = Country.query.order_by(Country.name).all()
    content_types = ContentType.query.order_by(ContentType.name).all()
    languages = Language.query.order_by(Language.name).all()
    owners = Owner.query.order_by(Owner.last_name).all()
    
    if request.method == 'POST':
        # Получаем данные из формы
        address = request.form.get('address', '').strip()
        caption = request.form.get('caption', '').strip()
        creation_date = request.form.get('creation_date', '').strip()
        last_update_date = request.form.get('last_update_date', '').strip()
        banners = request.form.get('banners') == 'on'
        followers = request.form.get('followers', '').strip()
        encoding_id = request.form.get('encoding_id', '').strip()
        country_id = request.form.get('country_id', '').strip()
        selected_content_types = request.form.getlist('content_types')
        selected_languages = request.form.getlist('languages')
        selected_owners = request.form.getlist('owners')
        
        # Валидация
        errors = []
        if not address:
            errors.append('Address is required')
        if not creation_date:
            errors.append('Creation date is required')
        if not last_update_date:
            errors.append('Last update date is required')
        
        # Проверка уникальности адреса
        if address and Site.query.filter_by(address=address).first():
            errors.append(f'Site with address "{address}" already exists!')
        
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('create_site.html', 
                                 title='Create Site',
                                 encodings=encodings,
                                 countries=countries,
                                 content_types=content_types,
                                 languages=languages,
                                 owners=owners,
                                 address=address,
                                 caption=caption,
                                 creation_date=creation_date,
                                 last_update_date=last_update_date,
                                 banners=banners,
                                 followers=followers,
                                 selected_encoding=encoding_id,
                                 selected_country=country_id,
                                 selected_content_types=selected_content_types,
                                 selected_languages=selected_languages,
                                 selected_owners=selected_owners)
        
        # Создаём сайт
        site = Site(
            address=address,
            caption=caption if caption else None,
            creation_date=datetime.strptime(creation_date, '%Y-%m-%d').date(),
            last_update_date=datetime.strptime(last_update_date, '%Y-%m-%d').date(),
            banners=banners,
            followers=int(followers) if followers else None,
            encoding_id=int(encoding_id) if encoding_id else None,
            country_id=int(country_id) if country_id else None
        )
        
        db.session.add(site)
        db.session.flush()  # Чтобы получить site.id
        
        # Добавляем связи многие-ко-многим
        for ct_id in selected_content_types:
            if ct_id:
                site.content_types.append(SiteToContentType(
                    site_id=site.id,
                    content_type_id=int(ct_id)
                ))
        
        for lang_id in selected_languages:
            if lang_id:
                site.languages.append(SiteToLanguage(
                    site_id=site.id,
                    language_id=int(lang_id)
                ))
        
        for owner_id in selected_owners:
            if owner_id:
                site.owners.append(SiteToOwner(
                    site_id=site.id,
                    owner_id=int(owner_id)
                ))
        
        db.session.commit()
        
        flash(f'Site "{address}" created successfully!', 'success')
        return redirect(url_for('sites.list'))
    
    return render_template('create_site.html', 
                         title='Create Site',
                         encodings=encodings,
                         countries=countries,
                         content_types=content_types,
                         languages=languages,
                         owners=owners,
                         address='',
                         caption='',
                         creation_date='',
                         last_update_date='',
                         banners=False,
                         followers='',
                         selected_encoding='',
                         selected_country='',
                         selected_content_types=[],
                         selected_languages=[],
                         selected_owners=[])

@ sites_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    """Редактирование сайта"""
    site = Site.query.get_or_404(id)
    encodings = Encoding.query.order_by(Encoding.name).all()
    countries = Country.query.order_by(Country.name).all()
    content_types = ContentType.query.order_by(ContentType.name).all()
    languages = Language.query.order_by(Language.name).all()
    owners = Owner.query.order_by(Owner.last_name).all()
    
    # Получаем текущие выбранные связи
    current_content_types = [str(ct.content_type_id) for ct in site.content_types]
    current_languages = [str(lang.language_id) for lang in site.languages]
    current_owners = [str(owner.owner_id) for owner in site.owners]
    
    if request.method == 'POST':
        # Получаем данные из формы
        address = request.form.get('address', '').strip()
        caption = request.form.get('caption', '').strip()
        creation_date = request.form.get('creation_date', '').strip()
        last_update_date = request.form.get('last_update_date', '').strip()
        banners = request.form.get('banners') == 'on'
        followers = request.form.get('followers', '').strip()
        encoding_id = request.form.get('encoding_id', '').strip()
        country_id = request.form.get('country_id', '').strip()
        selected_content_types = request.form.getlist('content_types')
        selected_languages = request.form.getlist('languages')
        selected_owners = request.form.getlist('owners')
        
        # Валидация
        errors = []
        if not address:
            errors.append('Address is required')
        if not creation_date:
            errors.append('Creation date is required')
        if not last_update_date:
            errors.append('Last update date is required')
        
        # Проверка уникальности адреса (исключая текущий)
        if address:
            existing = Site.query.filter(Site.address == address, Site.id != id).first()
            if existing:
                errors.append(f'Site with address "{address}" already exists!')
        
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('edit_site.html', 
                                 site=site,
                                 title='Edit Site',
                                 encodings=encodings,
                                 countries=countries,
                                 content_types=content_types,
                                 languages=languages,
                                 owners=owners,
                                 selected_encoding=encoding_id,
                                 selected_country=country_id,
                                 selected_content_types=selected_content_types,
                                 selected_languages=selected_languages,
                                 selected_owners=selected_owners)
        
        # Обновляем сайт
        site.address = address
        site.caption = caption if caption else None
        site.creation_date = datetime.strptime(creation_date, '%Y-%m-%d').date()
        site.last_update_date = datetime.strptime(last_update_date, '%Y-%m-%d').date()
        site.banners = banners
        site.followers = int(followers) if followers else None
        site.encoding_id = int(encoding_id) if encoding_id else None
        site.country_id = int(country_id) if country_id else None
        
        # Обновляем связи многие-ко-многим
        # Удаляем старые связи
        SiteToContentType.query.filter_by(site_id=site.id).delete()
        SiteToLanguage.query.filter_by(site_id=site.id).delete()
        SiteToOwner.query.filter_by(site_id=site.id).delete()
        
        # Добавляем новые связи
        for ct_id in selected_content_types:
            if ct_id:
                db.session.add(SiteToContentType(
                    site_id=site.id,
                    content_type_id=int(ct_id)
                ))
        
        for lang_id in selected_languages:
            if lang_id:
                db.session.add(SiteToLanguage(
                    site_id=site.id,
                    language_id=int(lang_id)
                ))
        
        for owner_id in selected_owners:
            if owner_id:
                db.session.add(SiteToOwner(
                    site_id=site.id,
                    owner_id=int(owner_id)
                ))
        
        db.session.commit()
        
        flash(f'Site "{address}" updated successfully!', 'success')
        return redirect(url_for('sites.list'))
    
    return render_template('edit_site.html', 
                         site=site,
                         title='Edit Site',
                         encodings=encodings,
                         countries=countries,
                         content_types=content_types,
                         languages=languages,
                         owners=owners,
                         selected_encoding=site.encoding_id,
                         selected_country=site.country_id,
                         selected_content_types=current_content_types,
                         selected_languages=current_languages,
                         selected_owners=current_owners)

@ sites_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    """Удаление сайта"""
    site = Site.query.get_or_404(id)
    address = site.address
    
    try:
        # Удаляем связи многие-ко-многим
        SiteToContentType.query.filter_by(site_id=site.id).delete()
        SiteToLanguage.query.filter_by(site_id=site.id).delete()
        SiteToOwner.query.filter_by(site_id=site.id).delete()
        
        db.session.delete(site)
        db.session.commit()
        flash(f'Site "{address}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Cannot delete site "{address}"!', 'danger')
    
    return redirect(url_for('sites.list'))