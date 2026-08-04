# alimento_feed.py
from odoo import models, fields


class AlimentoFeed(models.Model):
    _name = 'alimento.feed'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Alimento'

    name = fields.Char(
        string='Alimento',
        required=True,
        tracking=True
    )

    clave = fields.Char(
        required=True,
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