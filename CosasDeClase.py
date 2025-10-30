#variable
name = 'jordi'

#type

#
import request
import pydantic

#tuple son inmutables, el valor que le das al incio es el de siempre
name_set: set = {'jordi', 'jordi', 'jordi', 'alba'} #solo muestra los miembros que son distintos, guarda unicamente una verson sin repetir
#set solo trabaja con variabes simples, por ejempo con un dic no irá
#diccionario
students = {} #las {} detecta como diccionario a no ser que pongas set
students = {'name': 'jordi', 'age':25} # key: value
students[name]

#para tener un listado de diccionarios
students = [{'name': 'jordi', 'age': 25}, {'name': 'ori', 'age': 23}]# definirlo --> students: list[dict[str, str | int]] = [{'name': 'jordi', 'age': 25}, {'name': 'ori', 'age': 23}]
                                                                                                        #[key, valor de las variables]#
#buscar forma ideomatica python
import request
data = request.get(url='')
data.text # me da el objeto escrito, antes # data nos da un objeto, realmente este objeto es un json
#tenemos que buscar como extraer varios usuarios, por que de primera solo te da una, aquí nos da 1, y de aquí ver cosas como edades, generos, contras chulas
