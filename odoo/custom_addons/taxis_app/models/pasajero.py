from odoo import models, fields, api 

class pasajero(models.Model):
    _name = 'taxis_app.pasajero'
    _description = 'pasajero'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre del pasajero', required=True)
    telefono = fields.Char(string='Telefono del pasajero', required=True)
    sexo = fields.Selection(
        [('masculino', 'Masculino'),
         ('femenino', 'Femenino')],
    )
    edad = fields.Integer(string='Edad del pasajero', required=True)
    taxi_ids =fields.Many2many('taxis_app.taxi',
                               'taxis_app_pasajero_taxi_rel',
                               'pasajero_id',
                               'taxi_id',
                               string='Taxis favoritos',
                            )
