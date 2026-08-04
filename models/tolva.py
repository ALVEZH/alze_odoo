# alimento_tolva.py
from odoo import models, fields


class AlimentoTolva(models.Model):
    _name = 'alimento.tolva'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Tolva'

    name = fields.Char(
        string='Codigo',
        required=True,
        tracking=True
    )

    capacidad_ton = fields.Float(
        tracking=True
    )

    compartimientos = fields.Integer(
        default=1,
        tracking=True
    )

    active = fields.Boolean(
        default=True,
        tracking=True
    )