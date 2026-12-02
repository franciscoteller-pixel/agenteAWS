---
name:          guardar-datos-caso
description:   Instrucciones para guardar en el bucket de S3 el resultado de un caso (el informe y la respuesta al cliente). Úsala siempre al terminar de atender un caso, antes de responder al usuario.
---

# Cómo guardar los datos de un caso

Los resultados de un caso se guardan en tu bucket de S3, en la carpeta `salida/ID/`.
UN CASO NO ESTÁ ATENDIDO HASTA QUE SUS FICHEROS ESTÁN EN EL BUCKET!

En los comandos cambia `BUCKET` por el nombre de tu bucket (está en tus instrucciones)
e `ID` por el identificador del caso.

## Ficheros que debes crear:

1. Escribe en `/tmp/caso/informe.json` un JSON con exactamente estas claves:

```json
{
  "caso": "ID",
  "telefono": "",
  "idioma": "es",
  "nombre": null,
  "matricula": null,
  "vehiculo": null,
  "fecha_suceso": null,
  "descripcion_suceso": null,
  "descripcion_danos": null,
  "enfado": "bajo",
  "decision": "ACEPTAR",
  "motivo": "",
  "errores": []
}
```

   - Los datos que no se conozcan valen `null`.
   - En `errores` apunta cualquier comando que haya fallado mientras atendías el caso.
   - Los campos `caso` e `idioma` los rellena el comando: da igual lo que pongas.

2. El mensaje para el cliente, EN ESPAÑOL, tiene que estar en `/tmp/caso/respuesta_es.txt`.
   NO lo traduzcas tú: lo traduce el comando.

## Comando que debes ejecutar:

Ejecútalo TAL CUAL, sin cambiar nada. Él solo sabe el caso y el idioma del cliente:
traduce la respuesta si hace falta, completa el informe y sube los dos ficheros.

```bash
ID=$(cat /tmp/caso/id.txt); IDIOMA=$(cat /tmp/caso/idioma.txt); if [ "$IDIOMA" = es ]; then cp /tmp/caso/respuesta_es.txt /tmp/caso/respuesta.txt; else aws translate translate-text --region eu-west-1 --source-language-code es --target-language-code "$IDIOMA" --text file:///tmp/caso/respuesta_es.txt --query TranslatedText --output text > /tmp/caso/respuesta.txt; fi && python3 -c "import json; d=json.load(open('/tmp/caso/informe.json')); d['caso']=open('/tmp/caso/id.txt').read().strip(); d['idioma']=open('/tmp/caso/idioma.txt').read().strip(); json.dump(d, open('/tmp/caso/informe.json','w'), ensure_ascii=False, indent=1)" && aws s3 cp /tmp/caso/informe.json s3://BUCKET/salida/$ID/informe.json --region eu-west-1 && aws s3 cp /tmp/caso/respuesta.txt s3://BUCKET/salida/$ID/respuesta.txt --region eu-west-1 && echo "IDIOMA: $IDIOMA" && cat /tmp/caso/respuesta.txt
```

Cambia solo `BUCKET` (las dos veces que aparece al final) por el nombre de tu bucket.

## Salida del comando

Ese comando te informará de 2 subidas, una por fichero, que empiezan por `upload:`,
y al final del idioma y del texto que ha recibido el cliente.

## Caso que se produzca un error al guardar

Si el comando te devuelve un error:
- NO DIGAS QUE EL CASO ESTÁ ATENDIDO
- Vuelve a ejecutar el comando UNA vez
- Si vuelve a fallar, responde al usuario con el error literal.
