# Tarea Semana 3: Programación Tradicional y POO

**Estudiante:** Jimmy Espin

## Descripción

Este proyecto registra y presenta información básica de mascotas (nombre, especie y edad) con dos enfoques:

- **Programación Tradicional:** `programacion_tradicional/tradicional.py` utiliza variables y funciones, solicita los datos de una mascota por teclado y muestra el resultado.
- **Programación Orientada a Objetos:** `programacion_poo/mascota.py` define la clase `Mascota`, sus atributos y métodos. `programacion_poo/main.py` crea dos mascotas y ejecuta sus métodos.

## Estructura

```text
Semana_03/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Ejecución

Desde esta carpeta, ejecute cualquiera de los programas con Python:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## Reflexión

La solución tradicional organiza el proceso mediante variables y funciones que operan sobre datos compartidos. Es directa para un registro sencillo, aunque agregar y gestionar varias mascotas puede requerir más variables y lógica repetida. En POO, la clase `Mascota` agrupa los datos y las acciones relacionadas; cada objeto conserva sus propios atributos y puede utilizar los mismos métodos. Esta abstracción facilita representar varias mascotas y ampliar el sistema de forma más ordenada.
