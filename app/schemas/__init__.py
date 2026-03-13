from marshmallow import fields
from app.extensions import ma
from app.models import Snippet


class SnippetSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Snippet
        load_instance = True

    id = fields.Int(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


snippet_schema = SnippetSchema()
snippets_schema = SnippetSchema(many=True)
