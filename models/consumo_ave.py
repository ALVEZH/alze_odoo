from odoo import models, fields

class ConsumoAve(models.Model):
    _name = 'alimento.consumo.ave'
    _description = 'Consumo de Alimento por Edad del Ave'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'tipo_ave, semana_edad'

    tipo_ave = fields.Selection(
        [
            ('blanca', 'Blanca'),
            ('roja', 'Roja'),
        ],
        string='Tipo de Ave',
        required=True,
        tracking=True,
        default='blanca'
    )

    semana_edad = fields.Integer(
        string='Semana de Edad',
        required=True,
        tracking=True
    )

    consumo_kg = fields.Float(
        string='Consumo (Kg)',
        digits=(10, 3),
        required=True,
        tracking=True
    )

    active = fields.Boolean(
        default=True
    )

    _sql_constraints = [
        (
            'tipo_semana_unique',
            'unique(tipo_ave, semana_edad)',
            'Ya existe un registro para ese tipo de ave y esa semana de edad.'
        )
    ]