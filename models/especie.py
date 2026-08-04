from odoo import models, fields, api
from odoo.exceptions import ValidationError


class AlimentoEspecie(models.Model):
    _name = 'alimento.especie'
    _description = 'Especies'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(
        string='Especie',
        required=True,
        tracking=True
    )

    clave = fields.Char(
        string='Clave',
        required=True,
        tracking=True
    )

    active = fields.Boolean(
        default=True
    )

    _sql_constraints = [
        (
            'especie_name_unique',
            'unique(name)',
            'La especie ya existe.'
        ),
        (
            'especie_clave_unique',
            'unique(clave)',
            'La clave ya existe.'
        ),
    ]

    @api.constrains('clave')
    def _check_clave(self):
        for rec in self:
            if not rec.clave or not rec.clave.strip():
                raise ValidationError(
                    "La clave es obligatoria."
                )