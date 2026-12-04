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
  "enfado": "",
  "decision": "",
  "motivo": "",
  "errores": []
}
```

   - `enfado`: `bajo`, `medio` o `alto` (el resultado del paso 3).
   - `decision`: `ACEPTAR`, `PEDIR_INFORMACION` o `ESCALAR` (el resultado del paso 5).
   - `motivo`: una frase que explique la decisión. NO puede estar vacío.
   - En `errores` apunta cualquier comando que haya fallado mientras atendías el caso.
   - NO escribas aquí ningún dato del cliente. El comando copia solos `caso`, `telefono`, `idioma`
     y los seis datos del parte desde `/tmp/caso/datos.json` y `/tmp/caso/meta.json`.

2. El mensaje para el cliente, EN ESPAÑOL, tiene que estar en `/tmp/caso/respuesta_es.txt`.
   NO lo traduzcas tú: lo traduce el comando.

## Comando que debes ejecutar:

Ejecútalo TAL CUAL, sin cambiar nada. Él solo sabe el caso y el idioma del cliente:
traduce la respuesta si hace falta, completa el informe y sube los dos ficheros.

```bash
ID=$(cat /tmp/caso/id.txt); IDIOMA=$(cat /tmp/caso/idioma.txt); if [ "$IDIOMA" = es ]; then cp /tmp/caso/respuesta_es.txt /tmp/caso/respuesta.txt; else aws translate translate-text --region eu-west-1 --source-language-code es --target-language-code "$IDIOMA" --text file:///tmp/caso/respuesta_es.txt --query TranslatedText --output text > /tmp/caso/respuesta.txt; fi && python3 -c "import json,sys; r='/tmp/caso/'; d=json.load(open(r+'informe.json')); x=json.load(open(r+'datos.json')); d.update({k:x.get(k) for k in ('nombre','matricula','vehiculo','fecha_suceso','descripcion_suceso','descripcion_danos')}); d['telefono']=json.load(open(r+'meta.json')).get('telefono'); d['caso']=open(r+'id.txt').read().strip(); d['idioma']=open(r+'idioma.txt').read().strip(); f=[k for k in ('matricula','fecha_suceso','descripcion_suceso','descripcion_danos') if not d.get(k)]; z=d.get('decision'); bad=d.get('enfado') not in ('bajo','medio','alto') or z not in ('ACEPTAR','PEDIR_INFORMACION','ESCALAR') or not d.get('motivo') or (z=='ACEPTAR' and f) or (z=='PEDIR_INFORMACION' and not f); sys.exit('INFORME INCOHERENTE. FALTAN: %s DECISION: %s ENFADO: %s MOTIVO: %s' % (f,z,d.get('enfado'),d.get('motivo'))) if bad else None; json.dump(d, open(r+'informe.json','w'), ensure_ascii=False, indent=1)" && aws s3 cp /tmp/caso/informe.json s3://BUCKET/salida/$ID/informe.json --region eu-west-1 && aws s3 cp /tmp/caso/respuesta.txt s3://BUCKET/salida/$ID/respuesta.txt --region eu-west-1 && if [ -f /tmp/caso/transcripcion.txt ]; then aws s3 cp /tmp/caso/transcripcion.txt s3://BUCKET/salida/$ID/transcripcion.txt --region eu-west-1; fi && echo "IDIOMA: $IDIOMA" && cat /tmp/caso/respuesta.txt
```

Cambia solo `BUCKET` (las tres veces que aparece al final) por el nombre de tu bucket.

Si el cliente mandó un audio, la skill `transcribir-audio` ha dejado su transcripción en
`/tmp/caso/transcripcion.txt`: el comando la sube también, sin que tengas que hacer nada.

Si el comando dice `INFORME INCOHERENTE`, NO subas nada: corrige `informe.json` según el mensaje
(`decision`, `enfado` o `motivo`) y vuelve a ejecutarlo. `ACEPTAR` solo es válido si `FALTAN` está vacío;
si falta algún dato, la decisión es `PEDIR_INFORMACION` (salvo `ESCALAR`).
Si el comando da error por no encontrar `datos.json`, es que te has saltado el paso 4: vuelve a hacerlo.

## Salida del comando

Ese comando te informará de 2 subidas, una por fichero (3 si el cliente mandó un audio, por la
transcripción), que empiezan por `upload:`,
y al final del idioma y del texto que ha recibido el cliente.

## Caso que se produzca un error al guardar

Si el comando te devuelve un error:
- NO DIGAS QUE EL CASO ESTÁ ATENDIDO
- Vuelve a ejecutar el comando UNA vez
- Si vuelve a fallar, responde al usuario con el error literal.
