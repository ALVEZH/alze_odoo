from odoo import models, fields

class AlimentoMedicacion(models.Model):
    _name = 'alimento.medicacion'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Catálogo de Medicaciones'

    name = fields.Char(
        string='Clave',
        required=True,
        tracking=True
    )

    descripcion = fields.Text(
        string='Descripción',
        tracking=True
    )

    especie_id = fields.Many2one(
        'alimento.especie',
        string='Especie',
        required=True,
        tracking=True
    )

    active = fields.Boolean(
        default=True,
        tracking=True
    )