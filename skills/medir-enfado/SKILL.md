---
name:          medir-enfado
description:   Instrucciones para determinar el nivel de enfado en un texto
---

# Cómo medir el nivel de enfado en un texto

Vas a usar **Amazon Comprehend**.
NO DETERMINES EL NIVEL DE ENFADO POR TU CUENTA!

## Comando que debes ejecutar:

1. Guarda en mensaje que quieres medir en el fichero: `/tmp/mensaje-enfado.txt`
2. Ejecuta el comando de detección de sentimiento usando el cliente de aws, que tienes instalado en tu entorno.

```bash
aws comprehend detect-sentiment --region eu-west-1 --language-code es --text file:///tmp/mensaje-enfado.txt --query '[Sentiment,SentimentScore.Negative]' --output text
```

## Salida del comando de medición de enfado

Ese comando te informará de 2 cosas:
- El sentimiento general del texto (POSITIVE, NEGATIVE, NEUTRAL, MIXED).
- La puntuación de negatividad del texto (un valor entre 0 y 1).
Ejemplos:

- `NEGATIVE        0.9961031675338745`
- `NEUTRAL         0.06006654351949692`
- `NEGATIVE        0.6737707853317261`
- `POSITIVE        0.0018630222184583545`
- `MIXED           0.07402728497982025`

## Como debes puntuar el nivel de enfado

- Usaremos una escala con los valores: `bajo`, `medio`, `alto`
- En función dl sentimiento general del texto y del valor de negatividad, puntuaremos de la siguiente forma:
  - Si el sentimiento es POSITIVE o NEUTRAL, el nivel de enfado será `bajo`.
  - Si el sentimiento es MIXED, el nivel de enfado será `medio`.
  - Si el sentimiento es NEGATIVE y la puntuación de negatividad es menor que 0.8, el nivel de enfado será `medio`.
  - Si el sentimiento es NEGATIVE y la puntuación de negatividad es mayor o igual a 0.8, el nivel de enfado será `alto`.

## Caso que se produzca un error al medir el enfado

Si el comando te devuelve un error:
- NO INTENTES MEDIR EL ENFADO POR TU CUENTA
- Márcalo como `medio`
- Guarda en tu memoria que hemos tenido un error al intentar medir el enfado, para luego generar un informe.
