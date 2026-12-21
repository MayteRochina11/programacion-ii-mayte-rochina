from odoo import models, fields, api

class linea(models.Model):
    _name = 'taxis_app.linea'
    _description = 'linea'

    name = fields.Char(string='Nombre de la línea', required=True)
    zona = fields.Char(string='Zona')
    descripcion = fields.Text(string='Descripción')
    taxi_ids = fields.One2many('taxis_app.taxi', 'linea_id', string='Taxis de la línea')