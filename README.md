# Sistema de Gestión de Inventarios Mejorado

## Descripción
Este proyecto es un sistema de gestión de inventarios desarrollado en Python.
Permite agregar, actualizar, eliminar y mostrar productos, utilizando un archivo de texto para almacenar la información de forma persistente.

## Funcionalidades
- Agregar productos
- Eliminar productos
- Actualizar productos
- Mostrar inventario
- Guardado automático en archivo inventario.txt
- Carga automática del inventario al iniciar el programa
- Manejo de excepciones (FileNotFoundError, PermissionError)

## Almacenamiento
La información se guarda en el archivo:
inventario.txt

Si el archivo no existe, el programa lo crea automáticamente.

## Manejo de Excepciones
El sistema maneja posibles errores como:
- Archivo no encontrado
- Falta de permisos
- Errores en la lectura o escritura del archivo

## Cómo ejecutar el programa
1. Abrir el proyecto en PyCharm.
2. Ejecutar el archivo main.py.
3. Seguir las instrucciones del menú en consola.

## Autor
Melina Mendoza