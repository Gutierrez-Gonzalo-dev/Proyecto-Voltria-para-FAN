# Proyecto Voltria para la FUNDACIÓN AMIGOS DE LA NATURALEZA (FAN)

Es un sistema centralizado en apoyar el registro de voluntariado para FAN, con el fin de tener un mejor control sobre el mismo. Implementa también un sistema de control de registro de alertas y actividades en la fundación, facilitando la organización y la gestión del personal allegado a la fundación.

## Indice
- [Autores](#autores)
- [Descripción](#descripción)
- [Funcionalidades](#funcionalidades)
- [Tecnologías](#tecnologías)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Base de datos](#base-de-datos)
- [Configuración de la conexión](#configuración-de-la-conexión)
- [Ejecución](#ejecución)
- [Usuarios de prueba](#usuarios-de-prueba)
- [Reportes](#reportes)
- [Estado de desarrollo](#estado-de-desarrollo)
- [Documentación](#documentación)
## Autores

- Alfaro Callata Leonardo Fabián (*Product Owner*)  [@lxooamx](https://github.com/lxooamx) 
- Guardia Juchani Angel Gabriel (*Developer*) [@gabrielbeeprime12](https://github.com/gabrielbeeprime12)
- Gutierrez Gutierrez Gonzalo Richard (*Developer*) [@Gutierrez-Gonzalo-dev](https://github.com/Gutierrez-Gonzalo-dev)
- Valdivia Huarachi Carlos Ignacio (*Scrum Master*) [@IgnacioValGit](https://github.com/IgnacioValGit)

## Descripción

Sistema de voluntariado y capacitaciones para la Fundacion Amigos de la Naturaleza (FAN): centraliza solicitudes, actividades, inscripciones, asistencia y antecedenete territoriales, con perfiles diferenciados, reportes y bitacora.

## Funcionalidades

- inicio de sesion y cierre de sesion
- Solicitudes de ingreso al voluntariado y resolucion administrativa
- Comprobacion mediante la conexion a MySQL desde la misma interfaz
- Registro de los voluntariados
- Gestionar solicitudes, capacitaciones, salas, actividades, zonas
- Pogramacion y actualizaciones de las capacitacion con validacion fechas, capacidad de salas y cupos
- Dashboard diferentes por perfil y indicadores de participacion
- Mapa interactivo con capas de capacitaciones, salas y alertas según permisos; apertura externa en Google Maps.
- Gráficas históricas de superficie quemada en Bolivia, Santa Cruz y San Ignacio de Velasco.
- Reportes filtrados y exportación CSV.
- paneles de zonas afectadas, graficas ambientales, lugares de las capacitaciones y panorama ambiental
- Registro de asistencia

##  Tecnologías

| Tecnologia | Funcion |
|---|---|
| Python 3.10+ (recomendado) | Lógica y desarrollo de la aplicación |
| Tkinter / ttk | Interfaz gráfica de escritorio |
| PyMySQL | Conexión y consultas SQL |
| bcrypt | Hash de contraseñas con factor de costo 12 |
| hashlib / hmac | Procesamiento criptográfico y compatibilidad con hashes anteriores |
| Pillow | Imágenes de la interfaz |
| TkinterMapView | Cartografía interactiva |
| OpenStreetMap / Google Maps | Cartografía y consulta externa de ubicaciones |
| tkcalendar | Selector de fechas opcional |
| MariaDB 10.11.16 | Motor relacional registrado en el volcado SQL |
| InnoDB / utf8mb4 | Almacenamiento transaccional y codificación |
| XAMPP / phpMyAdmin 5.2.3 | Entorno local y administración de la base |
| CSV | Exportación de reportes |


## Estructura del proyecto

```text
VOLTRIA-ECO/
├── README.md
├── VOLTRIA_TKINTER_FINAL (2).py       # Aplicación principal
├── VOLTRIA_BD_COMPLETA_CORREGIDA(2).sql # Esquema y datos de demostración
├── VOLTRIA Informe.docx             # Informe académico
├── voltria_login_bg.jpg             
└── voltria_logo.png                 
```


### Arquitectura MVC

| Componente | Clase | Responsabilidad |
|---|---|---|
| Modelo | `ModeloVoltria` | Persistencia, reglas de negocio y auditoría |
| Controlador | `ControladorVoltria` | Sesión, validaciones y coordinación |
| Vista | `Voltria` | Ventanas, formularios, gráficas y navegación |
| Transacciones | `TransaccionMySQL` | Apertura de conexión, commit, rollback y cierre |

## Requisitos

- Python 3.10 o posterior recomendado; Tkinter disponible.
- MariaDB, preferentemente la versión 10.11.16 del volcado, o un entorno compatible previamente comprobado.
- XAMPP con el servicio de base de datos y phpMyAdmin, o una instalación equivalente.
- Internet para cartografía en línea y enlaces externos.
- PyMySQL y bcrypt obligatorios; Pillow, TkinterMapView y tkcalendar complementarios.

```bash
python --version
python -m tkinter
python -m pip install pymysql bcrypt pillow tkintermapview tkcalendar
```

## Instalación

1. entra al repositorio

```bash
git clone
 https://github.com/Gutierrez-Gonzalo-dev/Proyecto-Voltria-para-FAN/tree/main/VOLTRIA_FINAL
cd Proyecto-Voltria-para-FAN
   
2. Abre una terminal en la carpeta extraída.
3. Instala las dependencias:

   ```bash
   python -m pip install pymysql bcrypt pillow tkintermapview tkcalendar
   ```

4. Inicia el XAMPP. Inicia Apache Y MySQL.
5. Importa el archivo SQL como se explica a continuación.

## Base de datos

La Base de datos se llama `voltria (3)`. El script completo crea la base y sus tablas, carga datos sintéticos e incorpora claves primarias, claves foráneas, índices, restricciones, 25 triggers y una vista de auditoría.

### Importar  la base de datos

1. Abre `http://localhost/phpmyadmin/`.
3. En la opción **Importar**, selecciona `VOLTRIA_BD_COMPLETA_CORREGIDA(2).sql`.
4. Ejecuta la importación completa y verifica que aparezcan las nueve tablas y la vista.


| Tabla | Descripción |
|---|---|
| `usuario` | Cuentas, roles y credenciales |
| `voluntario` | Perfil, disponibilidad y estado |
| `solicitud` | Solicitudes y resolución |
| `zona` | Identificación territorial |
| `alerta` | Observaciones ambientales y coordenadas |
| `sala` | Espacios, ubicación y capacidad |
| `actividad` | Capacitaciones, fechas y cupos |
| `inscripcion` | Participación y asistencia |
| `bitacora` | Historial de operaciones |


## Integridad e auditoria

- Unicidad de correos, identificaciones y combinación actividad-voluntario.
- Relación compuesta entre sala y zona de una capacitación.
- Validaciones de cupo, capacidad, estado, fechas y coordenadas en el programa.
- Consultas parametrizadas y transacciones con confirmación o reversión.
- Triggers para registrar inserciones, actualizaciones y eliminaciones en las entidades auditadas; identificación del actor mediante un disparador de bitácora.
  
## Configuración de la conexión

El programa lee variables de entorno y, en Windows con XAMPP local, intenta identificar el puerto desde `mysql/bin/my.ini` si no se indicó uno explícitamente.

| Variable | Valor predeterminado |
|---|---|
| `VOLTRIA_DB_HOST` | `127.0.0.1` |
| `VOLTRIA_DB_PORT` | `3306` o puerto detectado de XAMPP |
| `VOLTRIA_DB_USER` | `root` |
| `VOLTRIA_DB_PASSWORD` | Vacío |
| `VOLTRIA_DB_NAME` | `voltria` |

Ejemplo en PowerShell (sustituye los valores por los de tu instalación):

```powershell
"VOLTRIA_DB_HOST" = "127.0.0.1"
"VOLTRIA_DB_PORT" = "3306"
"VOLTRIA_DB_USER" = "root"
"VOLTRIA_DB_PASSWORD" = ""
"VOLTRIA_DB_NAME" = "voltria"
```

## Ejecución

Desde la carpeta del proyecto:

```bash
python "VOLTRIA_TKINTER_FINAL .py"
```

En Windows también puedes utilizar:

```powershell
py "VOLTRIA_TKINTER_FINAL .py"
```

El flujo comienza con la pantalla de acceso y continúa hacia el dashboard y los módulos autorizados según el perfil autenticado.

## Usuarios de prueba

El esquema contempla cinco valores de rol: `Usuario`, `Voluntario`, `Coordinador`, `Admin` y `Superadmin`. El informe describe cuatro perfiles principales de interfaz; Superadmin comparte funcionalidades administrativas autorizadas.

| Rol | Función principal |
|---|---|
| Usuario | Consulta ambiental y solicitud de voluntariado |
| Voluntario | Participación, inscripciones y consulta de actividades propias |
| Coordinador | Capacitaciones, asignación y asistencia |
| Admin | Gestión administrativa y auditoría |

El SQL incluye cuentas de demostración con hashes bcrypt, no contraseñas en texto plano. Solicita al responsable del proyecto las credenciales de demostración autorizadas. El registro general utiliza Gmail; los perfiles institucionales usan el dominio de demostración `@voltria.eco.bo`, que no representa un servicio de correo operativo.

## Reportes

El módulo de reportes permite filtrar por zona, estado de la capacitación y rango de fechas. La exportación CSV contiene actividad, zona, fecha, estado, cupo, inscripciones confirmadas, asistentes y porcentaje de asistencia.

Los archivos CSV pueden abrirse con Excel u otras herramientas de hojas de cálculo.

## Estado de desarrollo

| Componente | Estado |
|---|---|
| Autenticación, roles, voluntariado y solicitudes | Implementado en código |
| Salas, capacitaciones, inscripciones y asistencia | Implementado en código |
| Alertas manuales, mapas y estadísticas | Implementado en código |
| Reportes CSV y bitácora | Implementado en código |
| Importación masiva de alertas CSV | Mejora futura según el informe |
| Pruebas integrales con MariaDB, concurrencia y recuperación | Pendientes de verificación documentada |
| Integración ambiental en tiempo real y versión web/móvil | Fuera del alcance actual / posibles mejoras |

Las actividades de demostración tienen fechas de noviembre y diciembre de 2026. Para probar nuevas inscripciones después de esas fechas, programa una actividad futura con inscripciones abiertas desde un perfil autorizado.


## Documentación
- [BITACORA.md](BITACORA.md)
- [interfar de las diferente versiones de Voltria](Mockups)
- [Scripts base de datos](Base_De_Datos)




