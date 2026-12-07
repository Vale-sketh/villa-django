import uuid

from django.db import migrations, models


def create_ticket_tokens(apps, schema_editor):
    Solicitud = apps.get_model('turismo', 'Solicitud')
    for solicitud in Solicitud.objects.filter(boleto_token__isnull=True).iterator():
        solicitud.boleto_token = uuid.uuid4()
        solicitud.save(update_fields=['boleto_token'])


class Migration(migrations.Migration):

    dependencies = [
        ('turismo', '0004_solicitud_telefono'),
    ]

    operations = [
        migrations.AddField(
            model_name='solicitud',
            name='boleto_token',
            field=models.UUIDField(editable=False, null=True),
        ),
        migrations.RunPython(create_ticket_tokens, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='solicitud',
            name='boleto_token',
            field=models.UUIDField(
                default=uuid.uuid4,
                editable=False,
                unique=True,
            ),
        ),
    ]
