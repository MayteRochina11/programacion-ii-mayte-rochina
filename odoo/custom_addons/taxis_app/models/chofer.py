from odoo import models, fields, api

class chofer(models.Model):
    _name = 'taxis_app.chofer'
    _description = 'chofer'

    name = fields.Char(string='Nombre del chofer', required=True)
    licencia= fields.Char(string='Licensia de conducir', required=True)
    telefono = fields.Char(string='Teléfono')
    taxi_ids = fields.One2many('taxis_app.taxi', 'nombre_chofer', string='Taxi del chofer')