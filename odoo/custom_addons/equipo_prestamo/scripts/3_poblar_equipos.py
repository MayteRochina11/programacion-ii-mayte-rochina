# -*- coding: utf-8 -*-
Equipo = env['equipo.prestamos.equipo']
EQUIPOS = [
    {'codigo': 'EQ-0101', 'name': 'Laptop dell latitude 5440', 'categoria': 'laptop'},
    {'codigo': 'EQ-0102', 'name': 'Tablet samsung galaxy tab', 'categoria': 'otro'},
    {'codigo': 'EQ-0103', 'name': 'PROYECTOR X3-18', 'categoria': 'proyector'},
    {'codigo': 'EQ-0104', 'name': 'CAMARA CANON EQ2', 'categoria': 'camara'},
    {'codigo': 'EQ-0105', 'name': 'Laptop MACBOOK AIR 5', 'categoria': 'laptop'},
]
creados = 0

for equipo in EQUIPOS:
    if Equipo.search_count([('codigo', '=', equipo['codigo'])]):
        print(f'El equipo {equipo["codigo"]} ya existe')
        continue
    Equipo.create(equipo)
    creados += 1
    print(f'Equipo {equipo["codigo"]} creado')

env.cr.commit()
total_equipos = Equipo.search_count([])
print(f'Se crearon {creados} equipos y ahora hay {total_equipos} equipos registrados')"""  """