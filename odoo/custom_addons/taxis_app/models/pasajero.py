from odoo import models, fields, api 

class pasajero(models.Model):
    _name = 'taxis_app.pasajero'
    _description = 'pasajero'

    nombre = fields.Char(string='Nombre del pasajero', required=True)
    telefono = fields.Char(string='Telefono del pasajero', required=True)
    sexo = fields.Selection(
        [('masculino', 'Masculino'),
         ('femenino', 'Femenino')],
    )
    edad = fields.Integer(string='Edad del pasajero', required=True)
