# alimento_chofer.py
from odoo import models, fields


class AlimentoChofer(models.Model):
    _name = 'alimento.chofer'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Chofer'

    name = fields.Char(
        string='Nombre',
        required=True,
        tracking=True
    )

    phone = fields.Char(
        string='Telefono',
        tracking=True
    )

    tolva_id = fields.Many2one(
        'alimento.tolva',
        string='Tolva Asignada',
        tracking=True
    )

    active = fields.Boolean(
        default=True,
        tracking=True
    )

    _sql_constraints = [
        (
            'unique_tolva',
            'unique(tolva_id)',
            'Esta tolva ya está asignada a otro chofer.'
        )
    ]