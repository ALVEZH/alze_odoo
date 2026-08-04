# alimento_destino.py
from odoo import models, fields


class AlimentoDestino(models.Model):
    _name = 'alimento.destino'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Destino'

    name = fields.Char(
        required=True,
        tracking=True
    )

    tipo = fields.Selection(
        [
            ('granja', 'Granja'),
            ('seccion', 'Seccion')
        ],
        default='granja',
        tracking=True
    )

    casetas = fields.Selection(
        [(str(i), str(i)) for i in range(1, 11)],
        string='Cantidad de Casetas',
        tracking=True
    )

    active = fields.Boolean(
        default=True,
        tracking=True
    )

    caseta_ids = fields.One2many(
        'alimento.caseta',
        'destino_id',
        string='Casetas'
    )