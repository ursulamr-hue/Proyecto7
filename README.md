# Proyecto7
trabajo udd
Sistema Inteligente de Análisis de Sentimientos

Proyecto M7 – Ciencia de Datos
Autora: Úrsula Miranda
Fecha: Febrero 2026

Descripción del Proyecto

En la actualidad, millones de personas publican opiniones en redes sociales, plataformas digitales y sitios de reseñas. Estas opiniones contienen información valiosa sobre la percepción de productos, servicios y experiencias.

Sin embargo, analizar manualmente miles de comentarios no es viable, consume tiempo y puede generar errores humanos.

Este proyecto desarrolla un sistema basado en Inteligencia Artificial capaz de analizar automáticamente textos y clasificarlos según su sentimiento (positivo o negativo). Además, el modelo fue implementado en una API REST y desplegado en la nube para su uso en producción.

Objetivo

Desarrollar un modelo de Machine Learning que permita:

Analizar textos automáticamente.

Clasificarlos según su sentimiento.

Implementarlo en una API REST.

Desplegarlo en la nube para uso real.

Análisis Exploratorio de Datos (EDA)

Se realizó un análisis exploratorio con el fin de comprender el dataset y garantizar su calidad.

Las tareas incluyeron:

Revisión del tamaño del dataset.

Análisis de completitud (valores nulos).

Exploración de la distribución de clases.

Análisis de la longitud promedio de los textos.

Se verificó que los datos estuvieran completos y que el dataset estuviera equilibrado, evitando sesgos en el entrenamiento del modelo.

Limpieza y Preparación de Datos

Para que el modelo pudiera procesar correctamente los textos, se realizaron los siguientes pasos:

Conversión de texto a minúsculas.

Eliminación de caracteres especiales.

Tokenización (división del texto en palabras).

Vectorización mediante TF-IDF.

Transformación del texto a formato numérico.

Este proceso permitió convertir lenguaje humano en datos estructurados que el modelo puede interpretar.

Modelos y Metodología

Se aplicaron técnicas de Machine Learning supervisado.

Se probaron diferentes algoritmos de clasificación:

Regresión Logística

Random Forest

Naive Bayes

Posteriormente se implementó un modelo de ensamble, combinando varios algoritmos para mejorar la precisión y reducir la varianza.

También se realizó ajuste de hiperparámetros (tuning) para optimizar el desempeño del modelo.

Visualización y Análisis de Resultados

Durante el proceso se generaron gráficas para evaluar el comportamiento del modelo:

Distribución de clases
Se visualizó la cantidad de textos positivos y negativos para asegurar equilibrio en el dataset.

Matriz de confusión
Permitió analizar:

Predicciones correctas

Errores del modelo

Tipo de errores más frecuentes

Estas visualizaciones facilitaron la interpretación del rendimiento del modelo.

Métricas de Rendimiento

Se utilizaron métricas fundamentales para evaluar el modelo:

Accuracy

Indica el porcentaje total de predicciones correctas.
Un valor alto significa que el modelo clasifica correctamente la mayoría de los textos.

F1-Score

Evalúa el equilibrio entre precisión y capacidad de detección.
Es especialmente útil cuando las clases pueden estar desbalanceadas.

Estas métricas permitieron validar que el modelo tiene un buen desempeño y estabilidad.

Ensamble y Optimización

Para mejorar los resultados:

Se combinaron varios modelos en un ensamble.

Se ajustaron hiperparámetros.

Se redujo la varianza del modelo.

Se mejoró la precisión general.

Este proceso permitió obtener un modelo más robusto y confiable para producción.

Implementación en API REST

El modelo fue implementado en una API REST que permite:

Enviar un texto mediante una solicitud HTTP.

Procesarlo automáticamente.

Recibir la predicción en formato JSON.

Ejemplo:

Entrada:
"El servicio fue excelente"

Salida:
{
"sentimiento": "positivo"
}

Esto permite que cualquier aplicación pueda integrar el modelo fácilmente.

Despliegue en la Nube

La API fue desplegada en la nube, permitiendo:

Acceso remoto.

Uso en producción.

Integración con otras aplicaciones.

Escalabilidad.

Aprendizajes Obtenidos


#
