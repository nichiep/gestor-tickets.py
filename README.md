# Gestor de tickets (Python)

Aplicación de consola para registrar tickets o tareas, asignarles una prioridad y marcarlas como hechas.
Los datos se guardan en un archivo JSON, así que no se pierden al cerrar el programa.
Hecha con **Python**, sin librerías externas.

> Existe una versión más completa de la misma idea, con API REST, base de datos y interfaz web, en
> [Gestor-Tickets (Node.js)](https://github.com/nichiep/Gestor-Tickets).

## Qué hace
- **Ver tareas:** lista todas con su número, estado (✅ hecha / ❌ pendiente), título y prioridad.
- **Agregar tarea:** pide el título y la prioridad (Baja / Media / Alta) y la guarda.
- **Marcar como hecha:** cambia el estado de la tarea elegida por su número.
- **Persistencia:** guarda todo en `tareas.json`, en la carpeta desde la que se ejecuta el programa.

## Requisitos
- Python 3.8 o superior (no hace falta instalar nada más)

## Cómo ejecutarlo
```bash
git clone https://github.com/nichiep/gestor-tickets.py.git
cd gestor-tickets.py
python gestor.py        # en Windows también: py gestor.py
```

## Ejemplo de uso
```
--- GESTOR DE TICKETS ---
1. Ver tareas
2. Agregar tarea
3. Marcar como hecha
4. Salir
> 2
Titulo: Impresora sin tinta
Prioridad Baja/Media/Alta: Alta
Tarea agregada!

> 1
0. ❌ Impresora sin tinta - Alta

> 3
Numero de tarea: 0
Hecha!
```

## Formato de los datos
Cada tarea se guarda en `tareas.json` con esta forma:
```json
[
  { "titulo": "Impresora sin tinta", "prioridad": "Alta", "hecha": false }
]
```

## Estructura
```
gestor.py   programa completo: carga/guarda el JSON y muestra el menú
```

## Próximas mejoras
- [ ] Validar los datos de entrada (número de tarea inválido, prioridad fuera de Baja/Media/Alta).
- [ ] Agregar estados (abierto / en curso / resuelto), solicitante y fecha de creación.
- [ ] Poder eliminar y reabrir tareas, y filtrar por prioridad.
- [ ] Separar la lógica del menú en funciones y agregar tests con `unittest`.

## Licencia
MIT