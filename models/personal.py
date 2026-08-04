from odoo import models, fields


class AlimentoPersonal(models.Model):
    _name = 'alimento.personal'
    _description = 'Personal Operativo'
    _rec_name = 'nombre_completo'

    nombre_completo = fields.Char(
        string='Nombre Completo',
        required=True
    )

    numero = fields.Char(
        string='Número',
        required=True
    )

    cargo = fields.Selection([
        ('supervisor', 'Supervisor de Turno'),
        ('despachador', 'Despachador de Tolvas'),
        ('basculista', 'Basculista'),
    ],
        string='Cargo',
        required=True
    )

    active = fields.Boolean(
        string='Activo',
        default=True
    )

    user_id = fields.Many2one(
        'res.users',
        string='Usuario'
    )