# from odoo import http


# class TaxisApp(http.Controller):
#     @http.route('/taxis_app/taxis_app', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/taxis_app/taxis_app/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('taxis_app.listing', {
#             'root': '/taxis_app/taxis_app',
#             'objects': http.request.env['taxis_app.taxis_app'].search([]),
#         })

#     @http.route('/taxis_app/taxis_app/objects/<model("taxis_app.taxis_app"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('taxis_app.object', {
#             'object': obj
#         })

