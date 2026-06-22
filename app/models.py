from app import db
from datetime import date

class ContentType(db.Model):
    __tablename__ = 'content_types'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    
    sites = db.relationship('SiteToContentType', back_populates='content_type')

class Country(db.Model):
    __tablename__ = 'countries'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    
    sites = db.relationship('Site', back_populates='country')

class Encoding(db.Model):
    __tablename__ = 'encodings'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    
    sites = db.relationship('Site', back_populates='encoding')

class Language(db.Model):
    __tablename__ = 'languages'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    
    sites = db.relationship('SiteToLanguage', back_populates='language')

class OwnerType(db.Model):
    __tablename__ = 'owner_types'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    
    owners = db.relationship('Owner', back_populates='owner_type')

class Owner(db.Model):
    __tablename__ = 'owners'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(128), nullable=False)
    middle_name = db.Column(db.String(128), nullable=False)
    last_name = db.Column(db.String(128), nullable=False)
    owner_type_id = db.Column(db.Integer, db.ForeignKey('websites.owner_types.id'), nullable=False)
    
    owner_type = db.relationship('OwnerType', back_populates='owners')
    sites = db.relationship('SiteToOwner', back_populates='owner')

class Site(db.Model):
    __tablename__ = 'sites'
    __table_args__ = {'schema': 'websites'}
    
    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(128), nullable=False, unique=True)
    caption = db.Column(db.Text, nullable=True)
    creation_date = db.Column(db.Date, nullable=False)
    last_update_date = db.Column(db.Date, nullable=False)
    banners = db.Column(db.Boolean, nullable=True)
    followers = db.Column(db.Integer, nullable=True)
    encoding_id = db.Column(db.Integer, db.ForeignKey('websites.encodings.id'), nullable=True)
    country_id = db.Column(db.Integer, db.ForeignKey('websites.countries.id'), nullable=True)
    
    encoding = db.relationship('Encoding', back_populates='sites')
    country = db.relationship('Country', back_populates='sites')
    content_types = db.relationship('SiteToContentType', back_populates='site')
    languages = db.relationship('SiteToLanguage', back_populates='site')
    owners = db.relationship('SiteToOwner', back_populates='site')

# Связующие таблицы
class SiteToContentType(db.Model):
    __tablename__ = 'site_to_content_type'
    __table_args__ = {'schema': 'websites'}
    
    site_id = db.Column(db.Integer, db.ForeignKey('websites.sites.id'), primary_key=True)
    content_type_id = db.Column(db.Integer, db.ForeignKey('websites.content_types.id'), primary_key=True)
    
    site = db.relationship('Site', back_populates='content_types')
    content_type = db.relationship('ContentType', back_populates='sites')

class SiteToLanguage(db.Model):
    __tablename__ = 'site_to_language'
    __table_args__ = {'schema': 'websites'}
    
    site_id = db.Column(db.Integer, db.ForeignKey('websites.sites.id'), primary_key=True)
    language_id = db.Column(db.Integer, db.ForeignKey('websites.languages.id'), primary_key=True)
    
    site = db.relationship('Site', back_populates='languages')
    language = db.relationship('Language', back_populates='sites')

class SiteToOwner(db.Model):
    __tablename__ = 'site_to_owner'
    __table_args__ = {'schema': 'websites'}
    
    site_id = db.Column(db.Integer, db.ForeignKey('websites.sites.id'), primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('websites.owners.id'), primary_key=True)
    
    site = db.relationship('Site', back_populates='owners')
    owner = db.relationship('Owner', back_populates='sites')