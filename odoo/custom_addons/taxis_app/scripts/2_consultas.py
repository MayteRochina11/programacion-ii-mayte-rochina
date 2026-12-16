Pasajero = env['taxis_app.pasajero']
pasajeros = Pasajero.search([])
pasajeros

Taxi = env['taxis_app.taxi']
taxis = Taxi.search([])
taxis

Chofer = env['taxis_app.chofer']
choferes = Chofer.search([])
choferes


#1
Chofer.create({'name': 'Alejo Maz', 'licencia': '1234231190', 'telefono': '0983562767', 
               'name': 'Maira Bal', 'licencia': '0987654321', 'telefono': '0987654321',
               'name': 'Juan Pérez', 'licencia': '1111111111', 'telefono': '0999999999',
               'name': 'María López', 'licencia': '2222222222', 'telefono': '0988888888',
               } )
#2
Taxi.create({'placa': 'ABC123', 'color': 'Blanco', 'nombre_chofer': 1,
              'placa': 'XYZ789', 'color': 'Negro', 'nombre_chofer': 2,
              'placa': 'DEF456', 'color': 'Rojo', 'nombre_chofer': 3,
              'placa': 'GHI012', 'color': 'Azul', 'nombre_chofer': 4,
              'placa': 'JKL345', 'color': 'Blanco', 'nombre_chofer': 5,
              } )

# 2.5  
if Pasajero.search_count([]) < 5:
    Pasajero.create([
        {'nombre': 'Ana Ruiz', 'telefono': '0981111111', 'sexo': 'femenino', 'edad': 22},
        {'nombre': 'Luis Mora', 'telefono': '0982222222', 'sexo': 'masculino', 'edad': 35},
        {'nombre': 'Elena Vega', 'telefono': '0983333333', 'sexo': 'femenino', 'edad': 28},
        {'nombre': 'Pedro León', 'telefono': '0984444444', 'sexo': 'masculino', 'edad': 45},
        {'nombre': 'Clara Paz', 'telefono': '0985555555', 'sexo': 'femenino', 'edad': 19},
    ])
    env.cr.commit()


#3

todos_choferes = Chofer.search([])
print("1.5 Registro con browse():", chofer_uno.id, chofer_uno.name, chofer_uno.licencia)


#4
chofer_uno = Chofer.browse(choferes[0].id)
print("1.5 Registro con browse():", chofer_uno.id, chofer_uno.name, chofer_uno.licencia)



# 5
taxis_amarillos = Taxi.search([('color', '=', 'Amarillo')])
print("1.6 Taxis amarillos:", taxis_amarillos.mapped('placa'))

# 6
chofer_uno.write({
    'name': 'Carlos Mendoza Actualizado',
    'telefono': '0999999999'
})
print("1.7 Chofer modificado:", chofer_uno.name, chofer_uno.telefono)

# 7
taxis_blancos = Taxi.search([('color', '=', 'Blanco')])
taxis_blancos.write({'color': 'Gris Plata'})
print("1.8 Taxis actualizados:", taxis_blancos.mapped(lambda t: f"{t.placa}: {t.color}"))

# 8
taxi_borrar = Taxi.browse(taxis[-1].id)
print("1.9 Antes de unlink() -> Existe:", taxi_borrar.exists(), "| Placa:", taxi_borrar.placa)
taxi_borrar.unlink()
print("1.9 Después de unlink() -> Existe:", taxi_borrar.exists())
# 9
taxis_de_carlos = Taxi.search([('nombre_chofer', '=', choferes[0].id)])
print("2.1 Taxis de Carlos:", taxis_de_carlos.mapped('placa'))
# 10   

consulta_logica = Taxi.search([
    '&',
        ('!', ('color', '=', 'Amarillo')),
        '|',
            ('placa', 'ilike', '1003'),
            ('placa', 'ilike', '1004')
])
print("2.3 Operadores lógicos (&, |, !):", consulta_logica.mapped(lambda t: f"{t.placa} ({t.color})"))

# 11
ordenados_limit = Chofer.search([], order='name desc', limit=3)
print("2.4 Orden descendente y limit=3:", ordenados_limit.mapped('name'))

# 12
pagina_1 = Chofer.search([], order='id asc', limit=2, offset=0)
pagina_2 = Chofer.search([], order='id asc', limit=2, offset=2)
print("2.5 Página 1 (offset 0):", pagina_1.mapped('name'))
print("2.5 Página 2 (offset 2):", pagina_2.mapped('name'))

# 13
taxis_chofer_carlos = Taxi.search([('nombre_chofer.licencia', '=', '1710000001')])
for t in taxis_chofer_carlos:
    print(f"2.6 Taxi {t.placa} -> Chofer: {t.nombre_chofer.name} | Teléfono: {t.nombre_chofer.telefono}")


#14
total_taxis = Taxi.search_count([])
total_amarillos = Taxi.search_count([('color', '=', 'Amarillo')])
print(f"3.1 Total taxis: {total_taxis} | Taxis amarillos: {total_amarillos}")

# 15
grupos_color = Taxi._read_group([], groupby=['color'], aggregates=['id:count'])
print("3.2 Taxis agrupados por color (id:count):")
3.2 Taxis agrupados por color (id:count):
for color, cantidad in grupos_color:
    print(f"   Color: {color} -> Cantidad: {cantidad}")

#16
suma_edades = Pasajero._read_group([], aggregates=['edad:sum'])[0][0]
print("3.3 Sumatoria de edades de pasajeros:", suma_edades)

#17
promedio_edad = Pasajero._read_group([], aggregates=['edad:avg'])[0][0]
print("3.4 Promedio de edad de pasajeros:", round(promedio_edad, 2))
#18
edad_min, edad_max = Pasajero._read_group([], aggregates=['edad:min', 'edad:max'])[0]
print(f"3.5 Edad mínima: {edad_min} | Edad máxima: {edad_max}")
#19
analisis_sexo = Pasajero._read_group(
    domain=[],
    groupby=['sexo'],
    aggregates=['id:count', 'edad:avg', 'edad:min', 'edad:max']
)
print("3.6 Análisis combinado por sexo:")
for sexo, cantidad, prom, minimo, maximo in analisis_sexo:
    print(f"   Sexo: {sexo} | Total: {cantidad} | Edad promedio: {prom:.1f} | Rango: {minimo}-{maximo} años")
