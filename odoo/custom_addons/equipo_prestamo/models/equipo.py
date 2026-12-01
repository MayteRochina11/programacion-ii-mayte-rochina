# models/equipo.py
from odoo import fields, models


class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo disponible para préstamo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de inventario')
    categoria = fields.Selection([
        ('laptop', 'Laptop'),
        ('proyector', 'Proyector'),
        ('camara', 'Cámara'),
        ('otro', 'Otro'),
    ], string='Categoría')
    marca = fields.Many2one('equipo.prestamos.marca', string='Marca')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')