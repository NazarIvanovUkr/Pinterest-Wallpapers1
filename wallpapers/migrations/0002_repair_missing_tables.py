
from django.db import migrations


def repair_tables(apps, schema_editor):
    Like = apps.get_model("wallpapers", "Like")
    Comment = apps.get_model("wallpapers", "Comment")

    existing_tables = schema_editor.connection.introspection.table_names()

    for model in (Like, Comment):
        table_name = model._meta.db_table

        if table_name not in existing_tables:
            schema_editor.create_model(model)
            existing_tables.append(table_name)


class Migration(migrations.Migration):

    dependencies = [
        ("wallpapers", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            repair_tables,
            migrations.RunPython.noop,
        ),
    ]
