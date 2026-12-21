from odoo import models, fields, api

class taxi(models.Model):
    _name ='taxis_app.taxi'
    _description = 'taxi'

    placa = fields.Char(string='Placa del tax', required =True)
    color= fields.Char(string='Color del taxi', required =True)
    nombre_chofer=fields.Many2one('taxis_app.chofer',string='Nombre del chofer', required=True)
    linea_id = fields.Many2one('taxis_app.linea', string='Línea', ondelete='set null')
    pasajero_ids = fields.Many2many('taxis_app.pasajero',
                                    'taxis_app_pasajero_taxi_rel',
                                    'taxi_id',
                                    'pasajero_id',
                                    string='Pasajeros frecuentes',
                                )
    