Restaurante App

Byron Abarca

Descripción
Restaurante App es un sistema desarrollado en Python utilizando el enfoque de Programación Orientada a Objetos. El proyecto permite administrar productos, usuarios y ventas dentro de un restaurante.


Objetivo
Aplicar los fundamentos de Programación Orientada a Objetos y el uso de colecciones para representar relaciones y operaciones entre objetos, incorporando persistencia de información mediante archivos JSON.

Estructura del proyecto
restaurante_app/
│
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
│
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
│
├── main.py
└── README.md
Funcionalidades
Registrar productos.

Registrar usuarios.

Mostrar productos registrados.

Mostrar usuarios registrados.

Realizar ventas.

Validar que el usuario exista.

Validar que el producto exista.

Validar la cantidad solicitada.

Comprobar el stock disponible.

Disminuir el stock después de una venta.

Registrar las ventas realizadas.

Consultar las ventas de un usuario.

Guardar y recuperar información mediante archivos JSON.


Reflexión

Al desarrollar este proyecto comprendí profundamente cómo aplicar la Programación Orientada a Objetos para modelar situaciones reales de forma clara y ordenada. Aprendí que cada clase debe representar una sola entidad —como un producto o un usuario— y contener solo sus datos y acciones propias, lo que hace que el código sea mucho más fácil de leer, corregir y volver a usar. También entendí lo fundamental que es establecer relaciones entre objetos: saber conectar un usuario con sus compras o un producto con su inventario evita repetir información y mantiene todo organizado. Además, trabajar con archivos me enseñó la importancia de guardar los datos de forma permanente; así, aunque cerremos el programa, la información sigue disponible y no se pierde. 