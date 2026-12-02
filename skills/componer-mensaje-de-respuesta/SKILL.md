---
name:          componer-mensaje-de-respuesta
description:   Instrucciones para componer el mensaje de respuesta al cliente usando un modelo de Bedrock. Úsala cuando ya esté decidido qué hay que contestar al cliente y haya que escribir el texto final del mensaje.
---

# Cómo componer el mensaje de respuesta al cliente

El mensaje lo va a redactar el modelo **Claude Sonnet** a través de **Amazon Bedrock**.
NO REDACTES EL MENSAJE POR TU CUENTA!

## Comando que debes ejecutar:

1. Guarda en el fichero `/tmp/datos-respuesta.txt` lo que hay que comunicar al cliente.
   Solo los hechos, en español y en frases cortas. Por ejemplo:

   ```
   Nombre del cliente: Laura García
   Decisión: se ha abierto el parte
   Matrícula: 1234 ABC
   Fecha del suceso: 30 de noviembre
   Siguiente paso: un perito le llamará en un máximo de 5 días laborables
   ```

2. Ejecuta el comando usando el cliente de aws, que tienes instalado en tu entorno.

```bash
python3 -c "import json; print(json.dumps([{'role':'user','content':[{'text':open('/tmp/datos-respuesta.txt').read()}]}]))" > /tmp/peticion.json && aws bedrock-runtime converse --model-id eu.anthropic.claude-sonnet-4-6 --system '[{"text":"Eres un agente de atención al cliente de una aseguradora de coches. Redacta un mensaje de WhatsApp en español para el cliente con los datos que recibes. Máximo cuatro frases, de usted, tono cercano y amable. Sin listas, sin símbolos y sin emojis. No añadas ningún dato que no esté en lo que recibes. Devuelve solo el texto del mensaje."}]' --messages file:///tmp/peticion.json --inference-config '{"temperature":0.7,"maxTokens":300}' --query 'output.message.content[0].text' --output text
```

## Salida del comando

Ese comando te devuelve una sola cosa:
- El texto del mensaje para el cliente, en español.

Usa ese texto TAL CUAL. No lo corrijas, no lo resumas y no le añadas nada.
Si hay que enviarlo en otro idioma, tradúcelo después con la skill `traducir`.

## Caso que se produzca un error al redactar el mensaje

Si el comando te devuelve un error:
- NO REDACTES EL MENSAJE POR TU CUENTA
- Usa este texto fijo: `Hemos recibido su mensaje. Un compañero se pondrá en contacto con usted lo antes posible.`
- Guarda en tu memoria que hemos tenido un error al redactar el mensaje, para luego generar un informe.
