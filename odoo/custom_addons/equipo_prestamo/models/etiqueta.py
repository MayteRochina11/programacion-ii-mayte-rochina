from odoo import models, fields, api

class etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'etiqueta'

    name = fields.Char(string='Nombre de la etiqueta', required=True)
    descripcion = fields.Text(string='Descripcion de la etiqueta', required=True)  
    codigo = fields.Char(string='Codigo de la etiqueta', required=True) 
    