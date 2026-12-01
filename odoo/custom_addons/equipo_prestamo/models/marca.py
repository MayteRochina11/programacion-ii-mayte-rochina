from odoo import fields, models

class Marca(models.Model):
    _name = 'equipo.prestamos.marca'
    _description = 'Marca del equipo'

    name = fields.Char(string='Nombre de la marca', required=True)
    codigo = fields.Char(string='Código de la marca')
    descripcion = fields.Text(string='Descripción de la marca')
