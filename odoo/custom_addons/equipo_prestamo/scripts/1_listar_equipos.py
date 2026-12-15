# -*- coding: utf-8 -*-
Equipo = env['equipo.prestamos.equipo']
ETIQUETAS=dict(Equipo._fields['estado'].selection)

equipos=Equipo.search([])
print(f'{len(equipos)} equipos registrados \n')

for estado, etiqueta in ETIQUETAS.items():
    grupo=equipos.filtered(lambda e: estado == e.estado)
    print(f'{etiqueta} ({len(grupo)})')
    for equipo in grupo:
        print(f'  {equipo.name} ({equipo.codigo or "sin código":<12})')
    print("___===___")

