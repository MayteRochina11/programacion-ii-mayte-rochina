# from odoo import http


# class EquipoPrestamo(http.Controller):
#     @http.route('/equipo_prestamo/equipo_prestamo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/equipo_prestamo/equipo_prestamo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('equipo_prestamo.listing', {
#             'root': '/equipo_prestamo/equipo_prestamo',
#             'objects': http.request.env['equipo_prestamo.equipo_prestamo'].search([]),
#         })

#     @http.route('/equipo_prestamo/equipo_prestamo/objects/<model("equipo_prestamo.equipo_prestamo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('equipo_prestamo.object', {
#             'object': obj
#         })

