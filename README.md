# Sistema de Gestión de Restaurante - POO en Python

**Estudiante:** Jenniffer Elizabeth Achina Narvaez  
**Asignatura:** Programación Orientada a Objetos - Semana 5  

## 📝 Descripción del Sistema
Este proyecto consiste en una aplicación modular básica para la gestión interna de un restaurante. Permite administrar un catálogo de productos comercializables (platos y bebidas) y un registro de los clientes del establecimiento mediante el paradigma de Programación Orientada a Objetos. El sistema demuestra la correcta comunicación entre módulos independientes, la creación de instancias y el manejo de colecciones de objetos en memoria.

## 📂 Estructura del Proyecto
La arquitectura del software sigue una organización modular dividida estrictamente por responsabilidades:
* **`modelos/`**: Aloja las clases de entidad pura (`Producto` y `Cliente`) encargadas de definir las estructuras de los datos individuales y sus tipos.
* **`servicios/`**: Contiene la lógica de negocio (`Restaurante`), encargada de centralizar el almacenamiento, manipulación y reporte de las entidades.
* **`main.py`**: Es el orquestador o punto de arranque del programa, encargado de inicializar los objetos, agregarlos al servicio y ejecutar el flujo de demostración en la consola.

## 📊 Tipos de Datos Utilizados
Se implementaron tanto tipos de datos primitivos como compuestos para estructurar la información del restaurante:
* **`str` (Cadena de texto):** Usado para datos identificativos como nombres de productos, nombres de clientes y números de cédula.
* **`int` (Entero):** Aplicado para magnitudes contables discretas, específicamente el stock disponible de cada producto.
* **`float` (Decimal):** Utilizado para valores numéricos con precisión monetaria como el precio de venta de los platos.
* **`bool` (Booleano):** Empleado como bandera lógica para determinar estados lógicos (`True`/`False`), como la condición de si un cliente es frecuente.
* **`list` (Tipo Compuesto):** Estructuras dinámicas orientadas a almacenar y agrupar colecciones homogéneas de objetos (`Producto` y `Cliente`) dentro de la clase de servicio.

## 💡 Reflexión Académica
El uso de **identificadores descriptivos** y **convenciones de nombres** (`PascalCase` para clases y `snake_case` para variables, métodos y archivos) es un pilar fundamental en el desarrollo profesional de software. Esta práctica transforma el código en una entidad autodocumentada, lo cual reduce drásticamente la dependencia de comentarios excesivos y facilita que otros desarrolladores comprendan la lógica rápidamente.

Por otra parte, la correcta asignación y anotación de **tipos de datos** previene errores lógicos en tiempo de ejecución, optimiza el comportamiento del programa y asegura la integridad de la información procesada. Finalmente, la **modularización** rompe la complejidad de un sistema monolítico; permite aislar responsabilidades en archivos independientes, promueve la reutilización del código, facilita las pruebas unitarias y garantiza que el proyecto pueda escalar de manera ordenada y eficiente a futuro.