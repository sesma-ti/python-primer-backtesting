# Evolution Investing - Backtesting

## Propósito del proyecto

## Módulos principales
Los módulos principales son el centro del proceso ejecutado por la aplicación.
- Backtesting.backtesting: Es el proceso central, que actúa como Mediator de todas las demás opciones
- Backtesting.context: Representa las variables globales compartidas por todas las clases
- Backtesting.operations: Representa los cálculos y los procesos específicos para la prueba diseñados por Evolution Investing
- Backtesting.hooks: Es la capa de extensibilidad, que provee puntos de acceso (hooks) a lo largo de todo el ciclo de vida del proceso

## Módulos secundarios
Los módulos secundarios son extras o apoyos para la interfaz o la usabilidad del backtesting.
- App.AppMoudle: Es una clase que facilita la utilización de código del backtesting y su extensibilidad
- Ui.ui: Es una interfaz de usuario para el backtesting