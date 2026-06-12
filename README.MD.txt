# Proyecto Módulo 2 - Fundamentos de Python

## Descripción

Este proyecto contiene la solución de dos ejercicios de validación y operaciones de datos en Python.

El objetivo principal fue practicar el uso de variables, entrada de datos con `input`, conversión de datos, estructuras condicionales `if`, `elif`, `else`, operadores lógicos y la función `len()`.

Los dos ejercicios incluidos son:

1. Validación de la longitud de una palabra.
2. Identificación del cuadrante de un punto en el plano cartesiano.

---

## Ejercicio 1: Longitud de una palabra

En este ejercicio el programa solicita al usuario que ingrese una palabra. Después, usando la función `len()`, se cuenta la cantidad de caracteres que tiene la palabra.

El programa valida tres casos:

* Si la palabra tiene entre 4 y 8 caracteres, se muestra que la palabra es correcta.
* Si la palabra tiene menos de 4 caracteres, se indica que hacen falta letras.
* Si la palabra tiene más de 8 caracteres, se indica que sobran letras.

Este ejercicio me ayudó a entender cómo guardar información en variables y cómo comparar valores numéricos usando condiciones.

---

## Ejercicio 2: Encuentra el cuadrante

En este ejercicio el programa solicita al usuario dos coordenadas: `X` y `Y`.

Primero se valida que ninguna coordenada sea igual a 0, ya que si una coordenada vale 0, el punto se encuentra sobre un eje y no pertenece a ningún cuadrante.

Después se usan condiciones para identificar el cuadrante:

* Si `X > 0` y `Y > 0`, el punto está en el cuadrante I.
* Si `X < 0` y `Y > 0`, el punto está en el cuadrante II.
* Si `X < 0` y `Y < 0`, el punto está en el cuadrante III.
* Si no se cumple ninguna de las condiciones anteriores, el punto está en el cuadrante IV.

Este ejercicio me ayudó a comprender mejor el uso de operadores lógicos como `and` y `or`.

---

## ¿Cómo hice el programa?

Primero analicé qué datos necesitaba pedir al usuario. En el primer ejercicio necesitaba una palabra, por lo que usé `input()` y después `len()` para contar sus caracteres.

Después usé condicionales para comparar la cantidad de caracteres y mostrar el mensaje correspondiente.

En el segundo ejercicio pedí dos coordenadas usando `input()` y las convertí a número decimal con `float()`. Luego validé si alguna coordenada era 0 usando `or`. Finalmente, usé varias condiciones con `and` para identificar el cuadrante correcto.

---

## Reflexión

Este proyecto me ayudó a practicar la lógica básica de programación en Python. Aprendí que antes de escribir código es importante entender el problema y dividirlo en pasos pequeños.

También comprendí mejor la diferencia entre `and` y `or`. `and` se usa cuando dos condiciones deben cumplirse al mismo tiempo, mientras que `or` se usa cuando basta con que una de las condiciones sea verdadera.

Además, reforcé el uso de variables, condicionales, entrada de datos y conversión de tipos. Estos temas son importantes porque permiten crear programas que toman decisiones dependiendo de los datos que ingresa el usuario.

---

## Tecnologías utilizadas

* Python 3
* GitHub

---

## Autor

Martín Olivas
