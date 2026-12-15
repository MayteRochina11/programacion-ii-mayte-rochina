# -*- coding: utf-8 -*-
Equipo = env['equipo.prestamos.equipo']
Prestamo=env['equipo.prestamos.prestamo']

print('Equipos : ', Equipo.search_count([]))
print('Préstamos : ', Prestamo.search_count([]))
print('Prestamos activos: ', Prestamo.search_count([('estado', '=', 'activo')]))

