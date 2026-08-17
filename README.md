# Proyecto Urban Routes

# Urban Routes - Automatización de pruebas

## Descripción del proyecto

Este proyecto tiene como objetivo automatizar pruebas funcionales de la aplicación web Urban Routes utilizando Selenium WebDriver y Python.

Las pruebas simulan diferentes acciones que puede realizar un usuario en la aplicación, como configurar una ruta, seleccionar una tarifa, introducir y confirmar un número de teléfono, agregar una tarjeta de crédito, escribir un mensaje para el conductor, seleccionar servicios adicionales y solicitar un taxi.

## Tecnologías y técnicas utilizadas

- **Python**: lenguaje utilizado para desarrollar las pruebas automatizadas.
- **Pytest**: framework utilizado para ejecutar y organizar las pruebas.
- **Selenium WebDriver**: herramienta utilizada para automatizar la interacción con la aplicación web.
- **Chrome WebDriver**: navegador utilizado para ejecutar las pruebas.
- **Page Object Model (POM)**: patrón utilizado para separar la lógica de interacción con la página de los casos de prueba.
- **WebDriverWait**: utilizado para implementar esperas explícitas y sincronizar las pruebas con el estado de los elementos.
- **Expected Conditions**: utilizadas para esperar condiciones específicas como elementos visibles, presentes o clickeables.
- **CSS Selectors y XPath**: utilizados como localizadores de elementos.
- **Performance logs**: utilizados para obtener el código de confirmación enviado al número de teléfono.
- **Clases y métodos reutilizables**: utilizados para organizar las acciones realizadas sobre la aplicación.

## Estructura del proyecto

```text
qa-project-Urban-Routes-es/
│
├── data/
│   └── data.py
│
├── helpers/
│   └── retrive_code.py
│
├── pages/
│   └── Urban_Routes_page.py
│
├── tests/
│   └── Tests_Urban_Routes.py
│
└── README.md
```

### `data/data.py`

Contiene los datos utilizados durante las pruebas, como:

- URL de Urban Routes.
- Dirección de origen.
- Dirección de destino.
- Número de teléfono.
- Número y código de tarjeta.
- Mensaje para el conductor.

### `helpers/retrive_code.py`

Contiene una función auxiliar que obtiene el código de confirmación del teléfono mediante los registros de rendimiento del navegador.

### `pages/Urban_Routes_page.py`

Contiene la clase `UrbanRoutesPage`, que implementa los localizadores y métodos necesarios para interactuar con los diferentes elementos de la aplicación.

### `tests/Tests_Urban_Routes.py`

Contiene los casos de prueba automatizados para verificar las principales funcionalidades de Urban Routes.

## Casos de prueba

1. **Configurar una ruta**
   - Introduce la dirección de origen.
   - Introduce la dirección de destino.
   - Comprueba que los valores ingresados sean correctos.

2. **Seleccionar la tarifa Comfort**
   - Solicita un taxi.
   - Selecciona la tarifa Comfort.
   - Comprueba que la tarifa seleccionada sea Comfort.

3. **Introducir y confirmar el número de teléfono**
   - Abre la ventana para introducir el número de teléfono.
   - Introduce el número.
   - Solicita el código de confirmación.
   - Obtiene el código mediante los registros de rendimiento.
   - Introduce el código y lo confirma.

4. **Agregar una tarjeta de crédito**
   - Abre el método de pago.
   - Selecciona la opción para agregar una tarjeta.
   - Introduce el número y código de la tarjeta.
   - Agrega la tarjeta.
   - Cierra la ventana del método de pago.

5. **Escribir un mensaje para el conductor**
   - Introduce un mensaje.
   - Comprueba que el mensaje ingresado sea correcto.

6. **Solicitar manta y pañuelos**
   - Activa la opción correspondiente.

7. **Agregar dos helados**
   - Presiona dos veces el botón para agregar helado.

8. **Comprobar la ventana de búsqueda de automóvil**
   - Solicita el taxi.
   - Espera a que aparezca la ventana de búsqueda de automóvil.
   - Comprueba que la ventana sea visible.
## Requisitos

Para ejecutar el proyecto es necesario tener instalado:

- **Python**
- **Google Chrome**
- **Selenium**
- **Pytest**



