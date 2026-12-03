from odoo import models, fields, api

class etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'etiqueta'

    name = fields.Char(string='Nombre de la etiqueta', required=True)   
    