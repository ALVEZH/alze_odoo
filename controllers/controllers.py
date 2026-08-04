# -*- coding: utf-8 -*-
# from odoo import http


# class AlimentoCatalogos(http.Controller):
#     @http.route('/alimento_catalogos/alimento_catalogos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/alimento_catalogos/alimento_catalogos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('alimento_catalogos.listing', {
#             'root': '/alimento_catalogos/alimento_catalogos',
#             'objects': http.request.env['alimento_catalogos.alimento_catalogos'].search([]),
#         })

#     @http.route('/alimento_catalogos/alimento_catalogos/objects/<model("alimento_catalogos.alimento_catalogos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('alimento_catalogos.object', {
#             'object': obj
#         })

