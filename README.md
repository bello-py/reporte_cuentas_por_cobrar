# Reporte de cuentas por cobrar

Programa en Python que convierte un archivo de ventas desordenado en un reporte de quién debe dinero y cuánto.

## Qué problema resuelve

Los negocios pequeños suelen llevar sus ventas en hojas de cálculo con errores: espacios sobrantes, mayúsculas mezcladas, precios con símbolo $, estados mal escritos y filas vacías. Este programa limpia esos datos y calcula lo que está pendiente de cobro.

## Qué recibe

Un archivo CSV con estas columnas, en este orden: Nombre, Producto, Cantidad, Precio, Estado.

## Qué entrega

- `deudas_pendientes.csv`: cada cliente con pago pendiente, lo que debe y el total.
- `filas_para_revisar.csv`: las filas que no pudo interpretar, con el motivo y el valor original.
- En pantalla: lista de los estados que corrigió automáticamente (por ejemplo, "Pendinte" -> "pendiente").

## Cómo usarlo

En la Terminal, dentro de la carpeta del proyecto:

    python3 leer_ventas.py

Escribe el nombre del archivo de ventas cuando lo pida.

## Decisiones de diseño

- El programa nunca ignora una fila sin avisar: o la procesa, o la corrige y lo informa, o la aparta con el motivo.
- Los estados mal escritos se corrigen solo si se parecen mucho a "pendiente" o "pagado".
- Las cantidades escritas con letras (por ejemplo, "dos") no se adivinan: se apartan para que una persona las revise.

## Limitaciones

- Espera las columnas en el orden indicado.
- No interpreta cantidades escritas con letras.
- Cada ejecución reemplaza los archivos de salida anteriores.

Autor: bello-py