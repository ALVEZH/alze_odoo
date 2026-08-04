from odoo import models, fields


class AlimentoCaseta(models.Model):
    _name = "alimento.caseta"
    _description = "Catálogo de Casetas"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "destino_id, name"

    name = fields.Char(
        string="Caseta",
        required=True,
        tracking=True,
    )

    destino_id = fields.Many2one(
        "alimento.destino",
        string="Destino",
        required=True,
        tracking=True,
        domain=[("active", "=", True)],
    )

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

    active = fields.Boolean(
        default=True,
        tracking=True,
    )

    _sql_constraints = [
        (
            "caseta_destino_unique",
            "unique(name,destino_id)",
            "Ya existe una caseta con ese nombre para este destino.",
        )
    ]