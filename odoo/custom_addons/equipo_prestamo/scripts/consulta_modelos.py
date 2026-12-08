#instancia modelo
Etiqueta=env[equipo.prestamos.etiqueta]
#recuperar datos de la base
etiquetas=Etiqueta.search([])
#
etiquetas
#imprimir ids
etiquetas.ids
#
etiquetas.mapped('name')

#tamaño de un arreglo de modelos 
len(arreglo)
len(etiquetas)

# filtrar
equipos.filtered(lambda e: e.estado == 'disponible')

#borrar cache

env.cr.rollback()
env.invalidate_all()# luego volver a volver a buscar los registros