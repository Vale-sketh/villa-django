from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('turismo', '0003_solicitud_usuario'),
    ]

    operations = [
        migrations.AddField(
            model_name='solicitud',
            name='telefono',
            field=models.CharField(default='', max_length=15),
            preserve_default=False,
        ),
    ]
