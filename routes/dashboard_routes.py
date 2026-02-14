from flask import Blueprint, request, jsonify
from models.project import Project, ProjectRecord
from models.base import db
from utils.jwt_helper import token_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/projects', methods=['GET'])
@token_required
def get_projects(current_user):
    try:
        projects = Project.query.filter_by(user_id=current_user.id).all()
        return jsonify([p.to_dict() for p in projects]), 200
    except Exception as e:
        import traceback
        with open('error.log', 'a') as f:
            f.write(f"Error in get_projects: {str(e)}\n")
            f.write(traceback.format_exc())
            f.write("-" * 20 + "\n")
        return jsonify({'message': str(e), 'trace': traceback.format_exc()}), 500

@dashboard_bp.route('/projects', methods=['POST'])
@token_required
def create_project(current_user):
    try:
        data = request.get_json()
        if not data:
            return jsonify({'message': 'No data provided'}), 400
            
        new_project = Project(
            user_id=current_user.id,
            name=data.get('name')
        )
        db.session.add(new_project)
        db.session.flush() # Get ID
        
        records = data.get('data', [])
        for r in records:
            record = ProjectRecord(
                project_id=new_project.id,
                vendor=r.get('vendor'),
                item=r.get('item'),
                price=r.get('price'),
                date=r.get('date'),
                # Adjust keys if needed based on Excel column names
                po_number=r.get('poNumber') or r.get('PO Number'),
                project_name=r.get('project') or r.get('Project Name')
            )
            db.session.add(record)
        
        db.session.commit()
        return jsonify(new_project.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        import traceback
        with open('error.log', 'a') as f:
            f.write(f"Error in create_project: {str(e)}\n")
            f.write(traceback.format_exc())
            f.write("-" * 20 + "\n")
        return jsonify({'message': str(e)}), 500

@dashboard_bp.route('/projects/<int:project_id>', methods=['DELETE'])
@token_required
def delete_project(current_user, project_id):
    try:
        project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
        if not project:
            return jsonify({'message': 'Project not found'}), 404
        
        db.session.delete(project)
        db.session.commit()
        return jsonify({'message': 'Deleted successfully'}), 200
    except Exception as e:
        import traceback
        with open('error.log', 'a') as f:
            f.write(f"Error in delete_project: {str(e)}\n")
            f.write(traceback.format_exc())
            f.write("-" * 20 + "\n")
        return jsonify({'message': str(e)}), 500
