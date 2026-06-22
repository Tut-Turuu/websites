from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    tables = [
        {'name': 'Content Types', 'endpoint': 'content_types.list'},
        {'name': 'Countries', 'endpoint': 'countries.list'},
        {'name': 'Encodings', 'endpoint': 'encodings.list'},
        {'name': 'Languages', 'endpoint': 'languages.list'},
        {'name': 'Owner Types', 'endpoint': 'owner_types.list'},
        {'name': 'Owners', 'endpoint': 'owners.list'},
        {'name': 'Sites', 'endpoint': 'sites.list'},
    ]
    return render_template('index.html', tables=tables)     