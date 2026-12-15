#instancia modelo
Etiqueta=env[equipo.prestamos.etiqueta]
#recuperar datos de la base
etiquetas=Etiqueta.search([])
#
etiquetas
#imprimir ids
etiquetas.ids
# ver lista de un campo especifico
etiquetas.mapped('name')

#tamaño de un arreglo de modelos 
len(arreglo)
len(etiquetas)

# filtrar datos de base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

#borrar cache

env.cr.rollback()
env.invalidate_all() # luego volver a volver a buscar los registros

# 
for equipo in equipos:
    print("Equipo 1: "+ equipo.name)
    print("Marca : "+equipo.marca_id.name)

# 
for equipo in equipos:
    print("Nombre del equipo: "+equipo.name)
    if (equipo.marca_id):
        print("marca: "+equipo.marca_id.name)

# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

Equipo = env['equipo.prestamos.equipos']
equipos = Equipo.search([])
for equipo in equipos:
    print("Nombre del equipo: " + equipo.name)
    if (equipo.marca_id):
        print("marca: " + equipo.marca_id.name)       

# Contexto usuario
env.user.name

# Consulta grupo de usuarios
env.ref('base.group_user') 

# Consulta de contexto
env.context

#sudo - privilegios elevados
env['equipo.prestamos.equipo'].sudo().search([])

semana10odoo_shell
#Teoria de conjuntos

a = Equipo.browse([1,2,3])
b=Equipo.browse([2,3,4])
# union
a | b
equipo.prestamos.equipo(1, 2, 3, 4)
# interseccion
a & b
equipo.prestamos.equipo(2, 3)
# diferencia
a - b 

# consultas
Equipo.search([('estado','=','disponible')])
Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'nueva laptop')])

Equipo.search([],order='name desc', limit=2, offset=0)

for equipo in Equipo.search([],order='name desc', limit=4, offset=0):
    print("nombre equipo : ", equipo.name)

cantidad_equipos_mantenimiento = Equipo.search_count([('estado', '=', 'mantenimiento')])
>>> print ("cantidad de quipos en mantenimiento : ", cantidad_equipos_mantenimiento)


Equipo.search_count([('estado','=','disponible')])
#dominios rango 
Equipo.search([('estado','in',['disponible', 'mantenimiento'])])
Equipo.search([('estado','in','disponible')])

equipos=Equipo.search_count([('name', 'like', 'MONI')])
equipos=Equipo.search_count([('name', 'ilike', 'MONI')])

equipos=Equipo.search_count([('name', 'not ilike', 'moni')])
>>> equipos

>>> equipos=Equipo.search_count([('id', '>=', 3)])
>>> equipos
2
>>> equipos=Equipo.search_count([('id', '>', 3)])
>>> equipos
1
>>> equipos=Equipo.search_count([('id', '<', 3)])
>>> equipos
2
>>> equipos=Equipo.search_count([('id', '<=', 3)])
>>> equipos
3
equipos=Equipo.search(['|', ( 'estado', '=', 'disponible'), ('categoria', '=', 'impresora') ])
>>> equipo
equipos=Equipo.search([('estado', '=', 'disponible'),'|', ( 'estado', '=', 'disponible'), ('categoria', '=', 'proyector') ])
>>> equpos
# 
filtro=[]
def dominio_equipos(self, categoria= None, solo_disponibles=False):
    filtro=[]
    if categoria:
        filtro.append(('categoria', '=', 'categoria'))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro) 


Etiqueta=env['equipo.prestamos.etiqueta']
>>> Etiqueta.create([{'name':'Equipo de oficina','codigo':'eq011', 'descripcion':'Equipos e oficina'}, {'name': 'Mesas de oficina', 'codigo': 'mesas', 'descripcion': 'mesas para la ute'}])
#para mandar los cambios a la base de datos
env.cr.commit()
# UPDATE POR GRUPO
Equipo.search([('categoria', '=', 'otro')]).write({'estado': 'mantenimiento'})
True
# UPDATE
etiqueta.write({'name': 'mesas de oficina updated'})

# muestra los datos
Equipo.search_read([('estado', '=', 'disponible')], ['name', 'codigo', 'categoria'])

Equipo.create({'name':'Monitor SAMSUNG', 'categoria':'otro' , 'codigo':'mon021', 'prestamo_ids': [Command.create({'solicitante_id':1, 'fecha_prestamo': '2026-12-01'}), Command.create({'solicitante_id':2, 'fecha_prestamo': '2026-12-12'}), ] })

env['equipo.prestamos.equipo']._read_group(
    domain=[('estado', '=', 'devuelto')],
    groupby=['estado'],
    aggregates=['id:count'],
)

contador=env['equipo.prestamos.equipo']._read_group(
    domain=[('estado', '=', 'devuelto')],
    groupby=['estado', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)
 Prestamos._read_group(domain=[],groupby=[],aggregates=['dias_atraso:sum'])
