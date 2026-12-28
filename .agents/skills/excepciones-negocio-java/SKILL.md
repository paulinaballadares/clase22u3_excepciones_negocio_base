---
name: excepciones-negocio-java
description: Reglas para crear y manejar excepciones de negocio en Java. Usar al crear o editar excepciones, validadores o controladores de errores.
---

# Excepciones de negocio en Java

1. Toda excepción de dominio hereda de NegocioException y define un codigoError.
2. Validar los datos al inicio del método y lanzar la excepción específica.
3. Manejar los errores en un controlador central, del catch específico al general.
4. Responder con código y mensaje claro, sin exponer trazas internas.
5. Prohibido dejar bloques catch vacíos.
6. Prohibido usar throw new Exception(...).