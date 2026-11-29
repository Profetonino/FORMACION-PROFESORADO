# Sesión 2 · Del sensor a la acción

**Micro:bit V2, Maqueen Plus V2 y ESP32 ACEBOTT**  
CEP Bollullos/Valverde · Código Escuela 4.0  
Docente: Juan Antonio Pérez Rodríguez · ProfeTonino  
Actualización: 12/11/2026

## Propósito y destinatarios

El profesorado participante ya conoce micro:bit. La primera parte es un repaso práctico: leer una entrada, interpretar un dato y producir una respuesta. Después se aplica la misma idea al robot Maqueen y a la placa ESP32 Plus. Las propuestas de micro:bit y Maqueen incluyen Primaria y Secundaria; ACEBOTT corresponde a Secundaria.

El objetivo es abrir proyectos preparados, explicar su lógica, modificar un parámetro con una intención y llevar una propuesta concreta al aula. La sesión no exige escribir todos los programas desde cero.

## Organización de los 220 minutos efectivos

| Parte | Duración | Acumulado |
|---|---:|---:|
| Presentación y rutina de trabajo | 10 min | 10 min |
| Micro:bit V2 | 65 min | 75 min |
| Cambio de material | 5 min | 80 min |
| Maqueen Plus V2 | 55 min | 135 min |
| Cambio de material | 5 min | 140 min |
| ESP32 Plus y ACECode | 65 min | 205 min |
| Puesta en común y transferencia al aula | 15 min | 220 min |

El descanso de la convocatoria se sitúa fuera de estos 220 minutos. Las propuestas de aula tienen sus propias duraciones: no se realizan completas durante el taller.

Trabajo en parejas; en tríos, se añade el papel de registro. Una persona programa, otra observa y comprueba. Se intercambian los papeles al cambiar de práctica. Antes de cargar, se anticipa el resultado; después se modifica una sola cosa y se compara.

## Materiales y archivos

- Ordenador, navegador y conexión para abrir los proyectos públicos de MakeCode y descargar los archivos de Drive.
- Micro:bit V2, cable USB de datos, expansión, servo y sensor infrarrojo del montaje P0/P6.
- Maqueen Plus V2 montado y su alimentación. Circuito de cinta negra sobre fondo claro y obstáculo ancho para el ultrasonido.
- ESP32 Plus y shield 9 en 1 para los primeros ejemplos. LM35 externo y LCD 1602 con adaptador I²C para el termómetro; cables adecuados a las etiquetas de cada módulo.
- Regla o cinta métrica, marcas de salida, hojas de registro y materiales ligeros de maqueta.

El archivo principal es `Taller-materiales-escuela-4.0.html`. Contiene estilos, imágenes y funciones; basta compartir ese archivo para abrir el material. Cada práctica enlaza su proyecto. MakeCode ofrece copias editables y descarga .hex; ACECode usa proyectos .sb3 descargados de Drive. Guardar un proyecto no equivale a cargarlo en la placa.

## Micro:bit V2 · 65 minutos

| Práctica | Tiempo | Idea central |
|---|---:|---|
| Luz y decisiones | 10 min | Lectura relativa 0–255, umbral 80 y dos iconos |
| Una barra que escucha | 10 min | Nivel de sonido relativo y escala del gráfico |
| Servo con A/B | 20 min | Eventos, dos posiciones y control desde Pines sin extensión adicional |
| Barrera con infrarrojo | 25 min | Entrada digital P6, condición y servo P0 |

La luz y el sonido integrados no se presentan como medidas calibradas en lux o decibelios. En el servo, 0° y 90° son órdenes: abierto y cerrado dependen de la mecánica. La barrera automática conserva la extensión Servos de su proyecto.

En la barrera se deshabilita la matriz con «activar LED = falso» porque P6 es compartido. Bajar el brillo a cero o borrar un icono no libera ese pin. Se distingue señal, alimentación y masa; se sigue la infografía de cada montaje. Las conexiones se cambian con la alimentación desconectada.

La web desarrolla propuestas de aula con objetivo, preparación, pasos, producto y evaluación. En Primaria se priorizan predicciones y explicaciones con maquetas; en Secundaria se añade documentación de condiciones, parámetros y resultados.

## Maqueen Plus V2 · 55 minutos

| Parte | Tiempo | Programa y observación |
|---|---:|---|
| Reconocer y preparar el robot | 5 min | Componentes, alimentación e inicialización |
| Movimiento y luces | 10 min | A ejecuta seis segundos: recta verde 2 s, curva izquierda amarilla 1 s, curva derecha morada 1 s y recta azul 2 s; final rojo y faros apagados. B no se usa en esta secuencia |
| Obstáculos | 15 min | Medir con el robot parado; después explorar: verde con distancia ≥20 cm; ante proximidad, parar, avisar y retroceder en curva 600 ms; volver a medir. Con 0 parar en amarillo. A inicia y B cancela en azul |
| Sigue líneas | 20 min | Ocho combinaciones I M D con recta 80, rapida 100 y lenta 40; curvas suaves o fuertes según el patrón |
| Cierre del bloque | 5 min | Explicar una decisión y una mejora apoyada en observaciones |

Las consignas de motor no expresan cm/s. La pausa mantiene una orden anterior; no detiene el motor por sí sola. En el programa de distancia, el desplazamiento del número por la matriz también consume tiempo: no se promete una lectura exactamente cada 200 ms.

En el sigue líneas, I es izquierdo cercano al centro (L1), M medio y D derecho cercano al centro (R1). Con línea negra de unos 2 cm sobre fondo claro se distinguen ocho patrones: 000 parar, 001 derecha fuerte, 010 recto, 011 derecha suave, 100 izquierda fuerte, 101 parar por ambigüedad, 110 izquierda suave y 111 recto lento. Las paradas 000 y 101 desactivan enMarcha; hay que recolocar y pulsar A. La última rama corresponde a 111, tras descartar los otros siete casos.

Solo hay una base de seguimiento. Para reducir el cabeceo, probar lenta 40 → 55 manteniendo recta 80 y rapida 100; después valorar bajar recta si llega demasiado rápido a las curvas. Cambiar un parámetro cada vez. No se promete eliminar las oscilaciones ni elegir ramales en cruces.

## ESP32 Plus y ACECode · 65 minutos

| Parte | Tiempo | Contenido |
|---|---:|---|
| Placa, editor, archivos y primer parpadeo | 15 min | ESP32, Modo de carga, apertura y guardado de .sb3, firmware frente a programa |
| Botón y luces | 10 min | SW1 controla el LED rojo; comparar extensión y GPIO |
| Sensores por puerto serie | 20 min | Potenciómetro, LDR y LM35, con sus escalas y unidades |
| Termómetro con LCD | 20 min | LM35 externo en GPIO35; estimación aproximada y presentación con un decimal |

Se utiliza ACECode Online en modo de carga, con Python generado por los bloques. La extensión 9 in 1 Easy Module Shield V1 reconoce los componentes integrados. La versión por GPIO hace explícita la correspondencia entre la serigrafía y el número de pin. No se mezclan ambas versiones dentro de un mismo ejemplo.

En el potenciómetro, el mapeo proporcional cambia la escala de entrada a 0–255 para el brillo. Redondear solo convierte el resultado final en entero. La LDR aporta un dato relativo, no lux; su umbral se elige a partir de observaciones. La estimación del LM35 por GPIO usa la configuración ADC que genera ese bloque y no se presenta como una medida calibrada.

### Termómetro con LCD · LM35 externo

- LM35 externo: señal S en GPIO35, V en 5 V y G en GND. No utiliza el bloque del LM35 del shield.
- LCD 1602 I²C: SDA en GPIO21, SCL en GPIO22, VCC en 5 V y GND común; dirección 0x27 del módulo probado. La LCD es el único dispositivo I²C de este montaje.
- Abrir 06-estacion-lm35-directo-lcd.sb3 en ACECode. Seleccionar ESP32, Modo de carga y Generación automática. Subir programa no es reinstalar el firmware.
- Leer GPIO35 en lecturaADC y calcular temperatura = lecturaADC × 110 ÷ 4095 + ajuste, con ajuste = 6 antes del bucle. La corrección se suma.
- La cuenta es una estimación nominal y el +6 °C es un ajuste local de la placa probada, basado en la diferencia observada respecto a su lectura de tensión calibrada. No procede de un termómetro externo ni garantiza exactitud en todo el rango. La referencia nominal de 1,1 V no significa que 4095 equivalga exactamente a esa tensión.
- Presentar redondear(temperatura × 10) ÷ 10: hasta un decimal. Se conserva el valor calculado en temperatura. Las columnas son 0–15 y las filas 0–1. No se usa desplazamiento de texto; se espera un segundo entre actualizaciones.
- Para examinar la entrada, imprimir lecturaADC por puerto serie. Esos números no son grados.

Las capturas se amplían al pulsar. La actividad de aula compara 30 s de referencia, 30 s con una mano próxima y 30 s de recuperación, con anotaciones cada cinco segundos. Producto: programa, tabla, gráfica y conclusión. Se explican tendencia, pequeñas oscilaciones y límites del ajuste. Este montaje no mide humedad ni presión.

## Cierre y transferencia · 15 minutos

Cada pareja elige una actividad para su etapa y concreta: qué aprenderá el alumnado, qué material necesita, qué producto entregará y qué observación permitirá valorar el aprendizaje. Comparte una modificación del programa y explica su efecto con los datos de sus ensayos.

Para revisar un programa se comprueba la correspondencia entre entrada, condición y salida; los pines; el tratamiento del dato; las unidades; las pausas; y el comportamiento en ambos casos de una decisión. Una captura debe coincidir con el archivo y con su explicación.


### Actualización final · 29/11/2026

La práctica final queda cerrada con LM35 externo y LCD, corrección aproximada de +6 °C y presentación con un decimal. Se sustituyen los ejemplos de estación con DHT11 o BMP280 en este recorrido. Se mantienen los demás bloques del taller.