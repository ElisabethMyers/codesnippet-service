from flask import Blueprint, jsonify, request
from marshmallow import ValidationError
from werkzeug.exceptions import BadRequest

from app.extensions import db
from app.models import Snippet
from app.schemas import snippet_schema, snippets_schema

snippets_blueprint = Blueprint("snippets", __name__, url_prefix="/snippets")

@snippets_blueprint.get("")
def list_snippets():
    snippets = db.session.scalars(db.select(Snippet).order_by(Snippet.id.asc())).all()
    return snippets_schema.dump(snippets), 200


@snippets_blueprint.get("/<int:snippet_id>")
def get_snippet(snippet_id):
    snippet = db.session.get(Snippet, snippet_id)
    if snippet is None:
        return jsonify({"error": "Snippet not found"}), 404
    return snippet_schema.dump(snippet), 200


@snippets_blueprint.post("")
def create_snippet():
    try:
        data = request.get_json()
    except BadRequest:
        return jsonify({"error": "Invalid JSON"}), 400

    if data is None:
        return jsonify({"error": "Invalid JSON"}), 400

    try:
        snippet = snippet_schema.load(data)
    except ValidationError as e:
        return jsonify({"error": e.messages}), 400

    db.session.add(snippet)
    db.session.commit()
    return snippet_schema.dump(snippet), 201


@snippets_blueprint.patch("/<int:snippet_id>")
def update_snippet(snippet_id):
    snippet = db.session.get(Snippet, snippet_id)
    if snippet is None:
        return jsonify({"error": "Snippet not found"}), 404

    try:
        data = request.get_json()
    except BadRequest:
        return jsonify({"error": "Invalid JSON"}), 400

    if data is None:
        return jsonify({"error": "Invalid JSON"}), 400

    try:
        snippet_schema.load(data, instance=snippet, partial=True)
    except ValidationError as e:
        return jsonify({"error": e.messages}), 400

    db.session.commit()
    return snippet_schema.dump(snippet), 200


@snippets_blueprint.delete("/<int:snippet_id>")
def delete_snippet(snippet_id):
    snippet = db.session.get(Snippet, snippet_id)
    if snippet is None:
        return jsonify({"error": "Snippet not found"}), 404

    db.session.delete(snippet)
    db.session.commit()
    return jsonify({"message": "Snippet deleted"}), 200
