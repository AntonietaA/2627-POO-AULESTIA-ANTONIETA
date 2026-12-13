# Tarea Semana 3: Programación Tradicional vs. POO

## Descripción

Este proyecto contiene dos soluciones para el mismo problema: registrar y mostrar la información básica de una mascota.

Los dos programas utilizan la fecha de nacimiento para calcular la edad actual:

- Programación Tradicional.
- Programación Orientada a Objetos.

## Datos registrados
Cada mascota maneja los siguientes datos:
- Nombre.
- Especie.
- Fecha de nacimiento.
- Edad calculada.

## Estructura del proyecto

```text
programacion_tradicional/
└── tradicional.py

programacion_poo/
├── mascota.py
└── main.py
```

## Reflexión

La Programación Tradicional organiza la solución mediante variables y funciones, haciendo que los datos sean mas extensos, de modo que puede haber confusión e incluso mayor dificultad de encontrar o modificar la información en volumenes grandes de datos, lo que complica su reutilización

La Programación Orientada a Objetos organiza el programa mediante una clase y objetos que integran atributos y comportamientos relacionados, permitiendo una mejor organización y mejor manejo de mayor cantidad de datos

Ambos paradigmas pueden resolver el mismo problema. Sin embargo, la POO permite representar los datos de forma mas estructurada, lo que hace que la información sea reutilizable y modificable con sus datos y métodos dentro de la misma clase.
