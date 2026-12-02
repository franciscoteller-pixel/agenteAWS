---
name:          extraer-datos-de-un-texto
description:   Instrucciones para extraer los datos de un parte (nombre, matrícula, vehículo, fecha, suceso y daños) del texto que ha escrito o dictado un cliente. Úsala siempre que tengas el texto del cliente en español y necesites sus datos.
---

# Cómo extraer los datos del mensaje de un cliente

Esta tarea la haces TÚ leyendo el texto. No hay ningún comando que ejecutar.
NO INVENTES NI SUPONGAS NINGÚN DATO!

## Datos que debes extraer

Trabaja con el texto del cliente EN ESPAÑOL. Saca estos seis datos:

- `nombre`: cómo dice llamarse el cliente.
- `matricula`: con el formato `1234 ABC` (cuatro cifras, un espacio y tres letras).
- `vehiculo`: marca y modelo.
- `fecha_suceso`: con el formato `AAAA-MM-DD`.
- `descripcion_suceso`: qué pasó, en una frase.
- `descripcion_danos`: qué se ha roto, en una frase.

## Reglas

- Si un dato NO aparece en el texto, su valor es `null`.
- Si la matrícula viene deletreada («ocho seis cuatro dos, erre, ese, te»), conviértela: `8642 RST`.
- Si la fecha es relativa («ayer», «esta mañana», «el sábado»), calcúlala a partir de la
  fecha de `/tmp/caso/meta.json`.
- NO completes un dato con lo que te parezca probable.

## Qué hacer con los datos extraídos

NO ESCRIBAS LOS DATOS COMO RESPUESTA! Si los escribes como texto, el caso se queda a medias.

Guarda los seis datos en el fichero `/tmp/caso/datos.json`, con tu herramienta de escritura de ficheros:

```json
{"nombre": null, "matricula": null, "vehiculo": null, "fecha_suceso": null, "descripcion_suceso": null, "descripcion_danos": null}
```

En cuanto el fichero esté guardado, continúa con el siguiente paso del caso SIN ESCRIBIR NADA MÁS.

## Caso que no puedas extraer nada

Si el texto está vacío o no se entiende:
- Deja los seis datos a `null`
- Guarda en tu memoria que no se han podido extraer datos, para luego generar un informe.
