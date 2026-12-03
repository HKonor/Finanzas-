from decimal import Decimal
from django.db import migrations, models
import django.db.models.deletion
import django.core.validators

class Migration(migrations.Migration):
    dependencies = [('core', '0004_abonodeuda_clave_solicitud_and_more')]
    operations = [
        migrations.AddField(
            model_name='presupuesto', name='origen_manual',
            field=models.CharField(default='Ingresos propios', max_length=150),
        ),
        migrations.AddField(
            model_name='presupuesto', name='prestamo_familiar',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='presupuesto', name='familiar_nombre',
            field=models.CharField(blank=True, max_length=150),
        ),
        migrations.AddField(
            model_name='presupuesto', name='monto_prestado',
            field=models.DecimalField(decimal_places=2, max_digits=14, default=Decimal('0.00'),
                                      validators=[django.core.validators.MinValueValidator(Decimal('0.00'))]),
        ),
        migrations.AddField(
            model_name='deuda', name='presupuesto_origen',
            field=models.OneToOneField(blank=True, null=True, related_name='deuda_familiar',
                                      on_delete=django.db.models.deletion.SET_NULL, to='core.presupuesto'),
        ),
    ]
