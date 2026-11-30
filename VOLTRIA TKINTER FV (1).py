import csv
import webbrowser
from urllib.parse import urlencode

try:
    from tkintermapview import TkinterMapView
except ImportError:
    TkinterMapView = None

import hashlib
import hmac
import os
import re
import base64
import tkinter as tk
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from tkinter import filedialog, ttk

try:
    import pymysql
    import bcrypt
except ModuleNotFoundError:
    raise SystemExit("Requiere: python -m pip install PyMySQL bcrypt") from None

VOLUNTEER_STATES = ("Activo", "Inactivo")
ACTIVITY_STATES = ("Próximamente", "Inscripciones abiertas", "En curso", "Finalizada", "Cancelada")
GREEN = "#154d3d"
RED = "#a02323"

MESES = ("Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic")

AREA_2024 = (117, 61, 57, 50, 157, 451, 1101, 3454, 4677)
BOLIVIA = [(-62.846, -22.035), (-63.987, -21.994), (-64.377, -22.798), (-64.965, -22.076), (-66.273, -21.832), (-67.107, -22.736), (-67.828, -22.873), (-68.22, -21.494), (-68.757, -20.373), (-68.442, -19.405), (-68.967, -18.982), (-69.1, -18.26), (-69.59, -17.58), (-68.96, -16.501), (-69.39, -15.66), (-69.16, -15.324), (-69.34, -14.953), (-68.949, -14.454), (-68.929, -13.603), (-68.88, -12.9), (-68.665, -12.561), (-69.53, -10.952), (-68.786, -11.036), (-68.271, -11.015), (-68.048, -10.712), (-67.174, -10.307), (-66.647, -9.931), (-65.338, -9.762), (-65.445, -10.511), (-65.322, -10.896), (-65.402, -11.566), (-64.316, -12.462), (-63.196, -12.627), (-62.803, -13.001), (-62.127, -13.199), (-61.713, -13.489), (-61.084, -13.479), (-60.503, -13.776), (-60.459, -14.354), (-60.264, -14.646), (-60.251, -15.077), (-60.543, -15.094), (-60.158, -16.258), (-58.241, -16.3), (-58.388, -16.877), (-58.281, -17.272), (-57.735, -17.552), (-57.498, -18.174), (-57.676, -18.962), (-57.95, -19.4), (-57.854, -19.97), (-58.166, -20.177), (-58.183, -19.868), (-59.115, -19.357), (-60.044, -19.343), (-61.786, -19.634), (-62.266, -20.514), (-62.291, -21.052), (-62.685, -22.249), (-62.846, -22.035)]

def matriz_geografica(puntos, filas=6, columnas=10):
    """Agrupa puntos en celdas de grados; la fila cero es el norte y la columna cero el oeste."""
    latitudes = [float(p["latitud"]) for p in puntos]
    longitudes = [float(p["longitud"]) for p in puntos]
    def extremos(valores, limite):
        margen = max((max(valores)-min(valores))*0.05, 0.0005)
        return max(-limite,min(valores)-margen), min(limite,max(valores)+margen)
    sur,norte=extremos(latitudes,90)
    oeste,este=extremos(longitudes,180)
    matriz=[[[] for _ in range(columnas)] for _ in range(filas)]
    for p,lat,lon in zip(puntos,latitudes,longitudes):
        f=min(filas-1,int((norte-lat)/(norte-sur)*filas))
        c=min(columnas-1,int((lon-oeste)/(este-oeste)*columnas))
        matriz[f][c].append(p)
    return matriz,(sur,norte,oeste,este)


def dibujar_mapa(c):
    """Mapa nacional esquemático, con referencias urbanas aproximadas."""
    c.delete("all")
    w,h=c.winfo_width(),c.winfo_height()
    if min(w,h)<100: return
    escala=min((w-44)/12.4,(h-65)/13.4)
    def xy(lon,lat):
        return (w/2+(lon+63.55)*escala,(h-30)/2-(lat+16.3)*escala)
    c.create_rectangle(0,0,w,h,fill="#f5f8f5",outline="")
    for lon in range(-68,-57,2):
        x,_=xy(lon,-16); c.create_line(x,10,x,h-42,fill="#e0e9e2",dash=(2,4))
    for lat in range(-22,-9,2):
        _,y=xy(-64,lat); c.create_line(10,y,w-10,y,fill="#e0e9e2",dash=(2,4))
    c.create_polygon(*[v for par in BOLIVIA for v in xy(*par)],fill="#d9eadc",outline="#58856d",width=1.6)
    ciudades=[("Cobija",-68.77,-11.03), ("Trinidad",-64.90,-14.83), ("La Paz",-68.15,-16.50),
              ("Cochabamba",-66.16,-17.39), ("Santa Cruz",-63.18,-17.78), ("Oruro",-67.11,-17.97),
              ("Sucre",-65.26,-19.04), ("Potosí",-65.75,-19.59), ("Tarija",-64.73,-21.53)]
    for nombre,lon,lat in ciudades:
        x,y=xy(lon,lat); c.create_oval(x-2,y-2,x+2,y+2,fill="#537765",outline="")
        if w>=245 and h>=230:
            # Desplaza los nombres cercanos para mantener la lectura.
            lado="e" if nombre in ("La Paz","Oruro","Potosí") else "w"
            c.create_text(x+(-5 if lado=="e" else 5),y,text=nombre,anchor=lado,fill="#36594a",font=("Arial",8))
    x,y=xy(-60.965,-16.378)
    c.create_oval(x-8,y-8,x+8,y+8,fill="#f6e7bf",outline="")
    c.create_oval(x-4,y-4,x+4,y+4,fill="#a65c12",outline="white")
    c.create_text(x-8,y-12,text="San Ignacio\nde Velasco",anchor="se",justify="right",fill="#754616",font=("Arial",8,"bold"))
    c.create_text(w-18,13,text="N",font=("Arial",9,"bold"),fill=GREEN)
    c.create_line(w-18,39,w-18,22,arrow="last",fill=GREEN,width=2)
    c.create_text(w/2,h-25,text="●  Sede municipal  ·  •  Capitales",fill="#79501e",font=("Arial",8))
    c.create_text(w/2,h-10,text="Mapa esquemático · Ubicaciones aproximadas",fill="#50665a",font=("Arial",8))


def dibujar_serie(c, etiquetas, series):
    import math
    c.delete("all")
    w,h=c.winfo_width(),c.winfo_height()
    if w<140 or h<90: return
    l,r,t,b=43,w-15,30,h-24
    maximo = max(1, max(max(s[2]) for s in series))
    base = 10**math.floor(math.log10(max(1, maximo/4)))
    paso = next(n * base for n in (1, 2, 5, 10) if n * base >= maximo/4)
    techo = math.ceil(maximo/paso) * paso
    marcas = range(0, techo+1, paso)
    for n in marcas:
        y=b-(b-t)*n/techo
        c.create_line(l,y,r,y,fill="#e1e8e2")
        c.create_text(l-6,y,text=f"{n:,}".replace(",","."),anchor="e",fill="#50665a",font=("Arial",8))
    dx=(r-l)/(len(etiquetas)-1)
    for i,mes in enumerate(etiquetas):
        if dx>=27 or i%2==0 or i==len(etiquetas)-1:
            c.create_text(l+i*dx,b+12,text=mes,fill="#50665a",font=("Arial",8))
    for j,(nombre,color,vals) in enumerate(series):
        xs=l+j*max(93,(r-l)/2)
        c.create_line(xs,10,xs+14,10,fill=color,width=2,dash=() if j==0 else (3,2))
        c.create_text(xs+19,10,text=nombre,anchor="w",fill=color,font=("Arial",8,"bold"))
        pts=[(l+i*dx,b-(b-t)*v/techo) for i,v in enumerate(vals)]
        if nombre == "Área quemada":
            for x,y in pts:
                ancho=max(3,min(18,dx*0.33))
                c.create_rectangle(x-ancho,y,x+ancho,b,fill=color,outline="")
            continue
        c.create_line(*[p for point in pts for p in point],fill=color,width=2,dash=() if j==0 else (4,3))
        for x,y in pts:
            if j==0: c.create_oval(x-3,y-3,x+3,y+3,fill=color,outline="white")
            else: c.create_rectangle(x-2,y-2,x+2,y+2,fill="white",outline=color,width=1.5)


def puerto_xampp(archivo):
    """Lee el puerto del servidor en my.ini. XAMPP usa 3306 por defecto."""
    try:
        lineas = archivo.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    except OSError:
        return 3306
    seccion = ""
    puerto = 3306
    for linea in lineas:
        linea = linea.split("#", 1)[0].split(";", 1)[0].strip()
        if linea.startswith("[") and linea.endswith("]"):
            seccion = linea.lower()
        elif seccion == "[mysqld]":
            clave, _, valor = linea.partition("=")
            if clave.strip().lower() == "port":
                numero = valor.strip().strip(chr(34) + chr(39))
                if numero.isascii() and numero.isdigit() and len(numero) <= 5 and 1 <= int(numero) <= 65535:
                    puerto = int(numero)
    return puerto

DB_HOST = os.getenv("VOLTRIA_DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("VOLTRIA_DB_PORT")
if DB_PORT is None:
    DB_PORT = 3306
    if os.name == "nt" and DB_HOST.lower() in ("localhost", "127.0.0.1"):
        carpeta = Path(os.getenv("XAMPP_HOME", os.getenv("SystemDrive", "C:") + "/xampp"))
        DB_PORT = puerto_xampp(carpeta / "mysql" / "bin" / "my.ini")
DB_USER = os.getenv("VOLTRIA_DB_USER", "root")
DB_PASSWORD = os.getenv("VOLTRIA_DB_PASSWORD", "")
DB_NAME = os.getenv("VOLTRIA_DB_NAME", "voltria")

HASH_COMPROBACION = b"$2b$12$J423RIZb82Atyph.x7J8t.eO1ExMFqJmbx6Xt6xB7F8rDpVUIBRoG"

def explicar_error_mysql(error):
    codigo = error.args[0] if error.args and isinstance(error.args[0], int) else None
    servidor = f"{DB_HOST}:{DB_PORT}"
    if codigo in (2002, 2003):
        detalle = f"No se pudo conectar con {servidor}. Comprueba que MySQL esté iniciado en XAMPP y que el puerto coincida."
    elif codigo in (2006, 2013):
        detalle = f"Se perdió la conexión con {servidor}. Comprueba que MySQL siga activo y vuelve a intentarlo."
    elif codigo == 1045:
        detalle = f"MySQL rechazó el acceso de {DB_USER}. Revisa DB_USER y DB_PASSWORD en la configuración de Python."
    elif codigo in (1044, 1142):
        detalle = f"La cuenta MySQL {DB_USER} necesita permisos sobre la base {DB_NAME} en {servidor}."
    elif codigo == 1049:
        detalle = f"El servidor {servidor} no encuentra la base {DB_NAME}. Comprueba su nombre en phpMyAdmin y el valor de DB_NAME."
    elif codigo in (1146, 1054):
        tipo = "tabla" if codigo == 1146 else "columna"
        mensaje = str(error.args[1]) if len(error.args) > 1 else ""
        nombre = re.search(r"'([a-zA-Z0-9_.]+)'", mensaje)
        objeto = f" {nombre.group(1)}" if nombre else ""
        detalle = f"Falta una {tipo}{objeto} en la consulta. Compara la estructura de {DB_NAME} con el archivo SQL importado en phpMyAdmin."
    else:
        detalle = f"Revisa el servicio MySQL y la base {DB_NAME} en {servidor}."
    prefijo = f"MySQL {codigo}" if codigo is not None else "MySQL"
    return f"{prefijo} · {detalle}"

class TransaccionMySQL:
    """Abre un cursor al entrar en with y termina la transacción al salir."""

    def __init__(self, actor_id=None):
        self.actor_id = actor_id

    def __enter__(self):
        try:
            puerto = int(DB_PORT)
            if not 1 <= puerto <= 65535:
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError("Revisa VOLTRIA_DB_PORT. El puerto debe ser un número entre 1 y 65535.") from None
        self.conexion = pymysql.connect(
            host=DB_HOST, port=puerto, user=DB_USER, password=DB_PASSWORD,
            database=DB_NAME, charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor,
            connect_timeout=5, read_timeout=8, write_timeout=8,
        )
        try:
            self.cursor = self.conexion.cursor()
            self.cursor.execute("""SET @actor_nombre=(SELECT CONCAT_WS(' ',nombre,apellido_paterno,apellido_materno)
                                    FROM usuario WHERE id_usuario=%s), @actor_rol=(SELECT rol FROM usuario WHERE id_usuario=%s)""",
                                (self.actor_id,self.actor_id))
            self.cursor.execute("SET @usuario_actual = %s, SESSION time_zone = '-04:00'", (self.actor_id,))
        except Exception:
            self.conexion.close()
            raise
        return self.cursor

    def __exit__(self, tipo_error, error, traza):
        try:
            self.cursor.close()
            if tipo_error is None:
                self.conexion.commit()
            else:
                self.conexion.rollback()
        except Exception:
            self.conexion.rollback()
            raise
        finally:
            self.conexion.close()
        return False


def leer_fecha_actividad(valor):
    """Acepta los minutos del formulario y los segundos del DATETIME importado."""
    for formato in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            fecha = datetime.strptime(valor, formato)
        except ValueError:
            continue
        if fecha.strftime(formato) == valor:
            return fecha
    raise ValueError("Usa AAAA-MM-DD HH:MM o AAAA-MM-DD HH:MM:SS.")


class ModeloVoltria:
    """Persistencia en MySQL y reglas transaccionales."""

    def __init__(self):
        self.actor_id = None

    def cursor_mysql(self):
        return TransaccionMySQL(self.actor_id)

    def anotar_evento(self, usuario, tabla, accion, detalle):
        self.ejecutar("""INSERT INTO bitacora (id_usuario, tabla_afectada, accion, detalle)
                         VALUES (%s, %s, %s, %s)""", (usuario, tabla, accion, detalle))

    def ejecutar(self, sql, valores):
        with self.cursor_mysql() as cursor:
            cursor.execute(sql, valores)


    def puntos_mapa(self):
        """La consulta de cada capa aplica el rol activo antes de recuperar coordenadas."""
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1", (self.actor_id,))
            cuenta = cursor.fetchone()
            if not cuenta:
                raise ValueError("Inicia sesión para consultar el mapa.")
            gestion = cuenta["rol"] in ("Admin","Superadmin","Coordinador")
            consulta = """SELECT a.id_actividad AS codigo, 'Capacitación' AS capa, a.nombre AS titulo,
                                 z.nombre AS zona, a.estado, a.latitud, a.longitud, a.lugar AS referencia
                          FROM actividad a JOIN zona z ON z.id_zona=a.id_zona"""
            if gestion:
                cursor.execute(consulta)
            elif cuenta["rol"] == "Voluntario":
                cursor.execute(consulta + """ JOIN inscripcion i ON i.id_actividad=a.id_actividad
                              JOIN voluntario v ON v.id_voluntario=i.id_voluntario
                              WHERE i.estado='Confirmada' AND v.id_usuario=%s AND v.activo=1""",(self.actor_id,))
            else:
                return []
            puntos = list(cursor.fetchall())
            if gestion:
                cursor.execute("""SELECT a.id_alerta AS codigo, 'Alerta' AS capa, a.tipo AS titulo,
                                         z.nombre AS zona, a.estado, a.latitud, a.longitud, a.referencia
                                  FROM alerta a JOIN zona z ON z.id_zona=a.id_zona WHERE a.activo=1""")
                puntos.extend(cursor.fetchall())
            return puntos

    def mover_alerta(self, codigo, latitud, longitud, anterior):
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1 FOR UPDATE", (self.actor_id,))
            actor = cursor.fetchone()
            if not actor or actor["rol"] not in ("Admin","Superadmin"):
                raise ValueError("Se requiere administración para editar alertas.")
            cursor.execute("SELECT latitud,longitud FROM alerta WHERE id_alerta=%s AND activo=1 FOR UPDATE",(codigo,))
            punto=cursor.fetchone()
            if not punto or (punto["latitud"],punto["longitud"]) != anterior:
                raise ValueError("La ubicación cambió. Actualiza el mapa antes de editar.")
            cursor.execute("UPDATE alerta SET latitud=%s,longitud=%s WHERE id_alerta=%s",(latitud,longitud,codigo))

    def leer_bitacora(self, buscar=""):
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1", (self.actor_id,))
            cuenta = cursor.fetchone()
            if not cuenta or cuenta["rol"] not in ("Admin", "Superadmin"):
                raise ValueError("La bitácora requiere una cuenta administradora.")
            cursor.execute("""SELECT * FROM v_bitacora_lectura
                              WHERE INSTR(CONCAT_WS(' ',id_bitacora,quien,rol,operacion,tabla_afectada,id_registro,detalle),%s)>0 OR %s=''
                              ORDER BY id_bitacora DESC LIMIT 200""",(buscar,buscar))
            return cursor.fetchall()

    @staticmethod
    def material_clave(clave):
        datos = clave.encode("utf-8")
        if len(datos) > 72:
            return "bcrypt_sha256$", base64.b64encode(hashlib.sha256(datos).digest())
        return "", datos

    def codificar_clave(self, clave):
        prefijo, datos = self.material_clave(clave)
        return prefijo + bcrypt.hashpw(datos, bcrypt.gensalt(rounds=12)).decode("ascii")

    def autenticar(self, correo, clave):
        if not correo or not 1 <= len(clave) <= 128:
            return None
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT id_usuario,password_hash FROM usuario WHERE correo=%s AND activo=1 FOR UPDATE", (correo,))
            cuenta = cursor.fetchone()
            prefijo, datos = self.material_clave(clave)
            if not cuenta:
                bcrypt.checkpw(datos, HASH_COMPROBACION)
                return None
            guardada = cuenta["password_hash"]
            if guardada.startswith("pbkdf2_sha256$"):
                try:
                    _, rondas, sal, esperado = guardada.split("$")
                    if not 100_000 <= int(rondas) <= 2_000_000:
                        return None
                    real = hashlib.pbkdf2_hmac("sha256", clave.encode("utf-8"), bytes.fromhex(sal), int(rondas))
                    if not hmac.compare_digest(real, bytes.fromhex(esperado)):
                        return None
                except ValueError:
                    return None
                cursor.execute("SET @usuario_actual=%s", (cuenta["id_usuario"],))
                cursor.execute("UPDATE usuario SET password_hash=%s WHERE id_usuario=%s",
                               (self.codificar_clave(clave), cuenta["id_usuario"]))
            else:
                if bool(prefijo) != guardada.startswith("bcrypt_sha256$"):
                    return None
                try:
                    if not bcrypt.checkpw(datos, guardada.removeprefix(prefijo).encode("ascii")):
                        return None
                except (ValueError, UnicodeError):
                    return None
            return cuenta["id_usuario"]

    def cargar_datos(self, cuenta_id):
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT id_usuario, nombre, apellido_paterno, apellido_materno, genero, correo, rol FROM usuario WHERE id_usuario=%s AND activo=1", (cuenta_id,))
            cuenta = cursor.fetchone()
            if cuenta is None:
                raise ValueError("La cuenta está inactiva.")
            admin = cuenta["rol"] in {"Admin", "Superadmin"}
            gestion = admin or cuenta["rol"] == "Coordinador"
            consulta = """SELECT v.*, u.nombre, u.apellido_paterno, u.apellido_materno, u.correo, u.genero,
                                 (SELECT s.estado FROM solicitud s WHERE s.id_voluntario=v.id_voluntario
                                  ORDER BY s.id_solicitud DESC LIMIT 1) AS revision
                          FROM voluntario v JOIN usuario u ON u.id_usuario=v.id_usuario"""
            cursor.execute(consulta + " ORDER BY v.id_voluntario" if admin else consulta + " WHERE u.id_usuario=%s",
                           () if admin else (cuenta_id,))
            voluntarios = {}
            for fila in cursor.fetchall():
                fila["estado"] = "Activo" if fila["activo"] else "Inactivo"
                fila["nombre_completo"] = " ".join(fila[k] for k in ("nombre","apellido_paterno","apellido_materno") if fila[k])
                voluntarios[fila["id_voluntario"]] = fila
            voluntario_id = None if admin else next(iter(voluntarios), None)
            cursor.execute("SELECT id_zona, nombre, municipio FROM zona WHERE activo=1 ORDER BY nombre")
            zonas = {z["id_zona"]: z["nombre"] for z in cursor.fetchall()}
            cursor.execute("""SELECT a.id_actividad,a.id_zona,a.id_alerta,a.nombre,a.fecha_actividad,a.lugar,a.cupo,a.estado,
                                 a.fecha_actividad AS fecha, z.nombre AS zona, z.municipio,
                                 (SELECT COUNT(*) FROM inscripcion i WHERE i.id_actividad=a.id_actividad
                                  AND i.estado <> 'Cancelada') AS inscritos
                              FROM actividad a JOIN zona z USING (id_zona) ORDER BY fecha_actividad""")
            actividades = {a["id_actividad"]: a for a in cursor.fetchall()}
            if gestion:
                cursor.execute("SELECT id_actividad,latitud,longitud FROM actividad")
                for ubicacion in cursor.fetchall():
                    actividades[ubicacion["id_actividad"]].update(ubicacion)
            cursor.execute("""SELECT a.*, z.nombre AS zona FROM alerta a JOIN zona z USING (id_zona)
                              WHERE a.activo=1 AND %s ORDER BY a.fecha_hora DESC""", (gestion,))
            alertas = {a["id_alerta"]: a for a in cursor.fetchall()}
            consulta = """SELECT i.*, a.nombre AS actividad, u.nombre AS nombre, u.apellido_paterno AS apellido
                          FROM inscripcion i JOIN actividad a USING (id_actividad)
                          JOIN voluntario v USING (id_voluntario) JOIN usuario u ON u.id_usuario=v.id_usuario"""
            cursor.execute(consulta if gestion else consulta+" WHERE i.id_voluntario=%s", () if gestion else (voluntario_id,))
            registros = cursor.fetchall()
            consulta = """SELECT s.*, u.nombre, u.apellido_paterno FROM solicitud s JOIN voluntario v USING (id_voluntario)
                          JOIN usuario u ON u.id_usuario=v.id_usuario"""
            cursor.execute(consulta+" ORDER BY s.id_solicitud DESC" if admin else consulta+" WHERE s.id_voluntario=%s ORDER BY s.id_solicitud DESC",
                           () if admin else (voluntario_id,))
            solicitudes = cursor.fetchall()
        return dict(cuenta=cuenta, admin=cuenta if admin else None, usuario_id=voluntario_id, voluntarios=voluntarios,
                    actividades=actividades, zonas=zonas, alertas=alertas, solicitudes=solicitudes, registros=registros,
                    inscripciones={x["id_actividad"] for x in registros if x["estado"]!="Cancelada"})

    def guardar_voluntario_sql(self, codigo, valores, anterior, perfil=False, password_hash=None):
        identidad = (valores["nombre"], valores["apellido_paterno"], valores["apellido_materno"] or None, valores["correo"])
        with self.cursor_mysql() as cursor:
            if codigo is None:
                cursor.execute("""INSERT INTO usuario (nombre,apellido_paterno,apellido_materno,correo,genero,password_hash,rol)
                                  VALUES (%s,%s,%s,%s,%s,%s,'Voluntario')""", (*identidad,valores["genero"],password_hash))
                usuario_id = cursor.lastrowid
            else:
                cursor.execute("SELECT id_usuario FROM voluntario WHERE id_voluntario=%s FOR UPDATE",(codigo,))
                registro = cursor.fetchone()
                if registro is None:
                    raise ValueError("El voluntario ya no está disponible.")
                usuario_id = registro["id_usuario"]
                cursor.execute("UPDATE usuario SET nombre=%s, apellido_paterno=%s, apellido_materno=%s, correo=%s WHERE id_usuario=%s",
                               (*identidad, usuario_id))
                if perfil:
                    cursor.execute("UPDATE voluntario SET disponibilidad=%s WHERE id_voluntario=%s",(valores["disponibilidad"],codigo))
                    return
            datos = (date.fromisoformat(valores["fecha_nacimiento"]), valores["carnet_identidad"], valores["disponibilidad"], valores["telefono"])
            if codigo is None:
                cursor.execute("""INSERT INTO voluntario (id_usuario,fecha_nacimiento,carnet_identidad,disponibilidad,telefono,activo)
                                  VALUES (%s,%s,%s,%s,%s,0)""", (usuario_id,*datos))
                cursor.execute("INSERT INTO solicitud (id_voluntario,motivo) VALUES (%s,%s)",(cursor.lastrowid,valores["motivo"]))
            else:
                cursor.execute("UPDATE usuario SET genero=%s WHERE id_usuario=%s",(valores["genero"],usuario_id))
                if valores["estado"]=="Activo":
                    cursor.execute("SELECT estado FROM solicitud WHERE id_voluntario=%s ORDER BY id_solicitud DESC LIMIT 1",(codigo,))
                    solicitud = cursor.fetchone()
                    if not solicitud or solicitud["estado"]!="Aprobada":
                        raise ValueError("Aprueba la solicitud antes de activar el perfil.")
                cursor.execute("""UPDATE voluntario SET fecha_nacimiento=%s,carnet_identidad=%s,disponibilidad=%s,telefono=%s,
                                  activo=%s WHERE id_voluntario=%s""",(*datos,int(valores["estado"]=="Activo"),codigo))

    def registrar_voluntario(self, valores):
        if not 8 <= len(valores["clave"]) <= 128 or valores["clave"] != valores["confirmar_clave"]:
            raise ValueError("Revisa la contraseña y su confirmación.")
        self.guardar_voluntario_sql(None,valores,None,password_hash=self.codificar_clave(valores["clave"]))

    def registrar_usuario(self, valores):
        clave = valores["clave"]
        if not 8 <= len(clave) <= 128 or clave != valores["confirmar_clave"]:
            raise ValueError("Revisa la contraseña y su confirmación.")
        with self.cursor_mysql() as cursor:
            cursor.execute("SET @alta_publica=1")
            cursor.execute("""INSERT INTO usuario
            (nombre, apellido_paterno, apellido_materno, genero, correo, password_hash, rol)
            VALUES (%s,%s,%s,%s,%s,%s,'Usuario')""",
            (valores["nombre"], valores["apellido_paterno"], valores["apellido_materno"] or None,
             valores["genero"], valores["correo"], self.codificar_clave(clave)))

    def registrar_coordinador(self, valores):
        if not 8 <= len(valores["clave"]) <= 128 or valores["clave"] != valores["confirmar_clave"]:
            raise ValueError("Revisa la contraseña y su confirmación.")
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1 FOR UPDATE",(self.actor_id,))
            actor = cursor.fetchone()
            if not actor or actor["rol"] not in ("Admin","Superadmin"):
                raise ValueError("Solo administración puede crear una cuenta de coordinación.")
            cursor.execute("""INSERT INTO usuario (nombre,apellido_paterno,apellido_materno,genero,correo,password_hash,rol)
                              VALUES (%s,%s,%s,%s,%s,%s,'Coordinador')""",
                           (valores["nombre"],valores["apellido_paterno"],valores["apellido_materno"] or None,
                            valores["genero"],valores["correo"],self.codificar_clave(valores["clave"])))

    def solicitar_ingreso(self, cuenta_id, valores):
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol, activo FROM usuario WHERE id_usuario=%s FOR UPDATE", (cuenta_id,))
            cuenta = cursor.fetchone()
            if cuenta_id != self.actor_id or not cuenta or not cuenta["activo"] or cuenta["rol"] not in ("Usuario", "Voluntario"):
                raise ValueError("Revisa la cuenta antes de solicitar el ingreso.")
            cursor.execute("SELECT id_voluntario, activo FROM voluntario WHERE id_usuario=%s FOR UPDATE", (cuenta_id,))
            perfil = cursor.fetchone()
            datos = (valores["fecha_nacimiento"], valores["carnet_identidad"], valores["disponibilidad"], valores["telefono"])
            if perfil:
                vid = perfil["id_voluntario"]
                cursor.execute("SELECT estado FROM solicitud WHERE id_voluntario=%s ORDER BY id_solicitud DESC LIMIT 1", (vid,))
                ultima = cursor.fetchone()
                if perfil["activo"] or (ultima and ultima["estado"] != "Rechazada"):
                    raise ValueError("Consulta el estado de tu solicitud en Mi solicitud.")
                cursor.execute("""UPDATE voluntario SET fecha_nacimiento=%s, carnet_identidad=%s,
                    disponibilidad=%s, telefono=%s WHERE id_voluntario=%s""", (*datos, vid))
            else:
                cursor.execute("""INSERT INTO voluntario
                    (fecha_nacimiento,carnet_identidad,disponibilidad,telefono,id_usuario,activo)
                    VALUES (%s,%s,%s,%s,%s,0)""", (*datos, cuenta_id))
                vid = cursor.lastrowid
            cursor.execute("INSERT INTO solicitud (id_voluntario,motivo) VALUES (%s,%s)", (vid, valores["motivo"]))

    def guardar_perfil_admin(self, cuenta_id, valores, anterior):
        self.ejecutar("UPDATE usuario SET nombre=%s, correo=%s WHERE id_usuario=%s AND rol IN ('Admin','Superadmin','Coordinador')",
                      (valores["nombre"],valores["correo"],cuenta_id))

    def resolver(self, solicitud, cuenta, estado):
        if estado not in ("Aprobada","Rechazada"):
            raise ValueError("Revisa el estado elegido.")
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1",(cuenta,))
            revisor = cursor.fetchone()
            if cuenta != self.actor_id or not revisor or revisor["rol"] not in ("Admin","Superadmin"):
                raise ValueError("Se requiere una cuenta administradora.")
            cursor.execute("SELECT id_voluntario, estado FROM solicitud WHERE id_solicitud=%s FOR UPDATE",(solicitud,))
            s = cursor.fetchone()
            if not s or s["estado"]!="Pendiente":
                raise ValueError("La solicitud ya se resolvió.")
            cursor.execute("UPDATE solicitud SET estado=%s, id_usuario_revisor=%s, fecha_resolucion=NOW() WHERE id_solicitud=%s",
                           (estado,cuenta,solicitud))
            cursor.execute("UPDATE voluntario SET activo=%s WHERE id_voluntario=%s",(int(estado=="Aprobada"),s["id_voluntario"]))

            if estado == "Aprobada":
                cursor.execute("""UPDATE usuario u JOIN voluntario v ON v.id_usuario=u.id_usuario
                    SET u.rol='Voluntario' WHERE v.id_voluntario=%s AND u.rol='Usuario'""", (s["id_voluntario"],))

    def verificar_gestion(self, cursor):
        cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1 FOR UPDATE", (self.actor_id,))
        cuenta = cursor.fetchone()
        if not cuenta or cuenta["rol"] not in ("Admin", "Superadmin", "Coordinador"):
            raise ValueError("Se requiere un perfil de administración o coordinación.")

    def guardar_actividad_sql(self, codigo, valores, anterior):
        zona = int(valores["zona"].split(" · ")[0])
        alerta = None if valores["alerta"]=="Ninguna" else int(valores["alerta"].split(" · ")[0])
        cupo = int(valores["cupo"])
        fecha = leer_fecha_actividad(valores["fecha"])
        # Preserva coordenadas si llama una versión anterior del formulario.
        lat = valores.get("latitud",(anterior or {}).get("latitud"))
        lon = valores.get("longitud",(anterior or {}).get("longitud"))
        lat = None if lat in ("",None) else lat
        lon = None if lon in ("",None) else lon
        datos = (zona,alerta,valores["nombre"],fecha,valores["lugar"],cupo,valores["estado"],lat,lon)
        with self.cursor_mysql() as cursor:
            self.verificar_gestion(cursor)
            if alerta:
                cursor.execute("SELECT id_zona FROM alerta WHERE id_alerta=%s",(alerta,))
                registro = cursor.fetchone()
                if not registro or registro["id_zona"]!=zona:
                    raise ValueError("Elige una alerta de la zona seleccionada.")
            if codigo is None:
                cursor.execute("INSERT INTO actividad (id_zona,id_alerta,nombre,fecha_actividad,lugar,cupo,estado,latitud,longitud) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",datos)
            else:
                cursor.execute("SELECT id_actividad,latitud,longitud FROM actividad WHERE id_actividad=%s FOR UPDATE",(codigo,))
                vigente = cursor.fetchone()
                if not vigente:
                    raise ValueError("La actividad ya no está disponible.")
                if anterior is not None and "latitud" in anterior and (vigente["latitud"],vigente["longitud"]) != (anterior["latitud"],anterior["longitud"]):
                    raise ValueError("El punto de encuentro cambió. Actualiza los datos antes de editar.")
                cursor.execute("SELECT COUNT(*) AS total FROM inscripcion WHERE id_actividad=%s AND estado<>'Cancelada'",(codigo,))
                if cupo < cursor.fetchone()["total"]:
                    raise ValueError("El cupo no puede ser menor que las inscripciones vigentes.")
                cursor.execute("UPDATE actividad SET id_zona=%s,id_alerta=%s,nombre=%s,fecha_actividad=%s,lugar=%s,cupo=%s,estado=%s,latitud=%s,longitud=%s WHERE id_actividad=%s",(*datos,codigo))

    def crear_zona(self,nombre):
        self.ejecutar("INSERT INTO zona (nombre,departamento,municipio) VALUES (%s,'SC','San Ignacio de Velasco')",(nombre,))

    def crear_alerta(self,v):
        zona=int(v["zona"].split(" · ")[0])
        self.ejecutar("""INSERT INTO alerta (id_zona,tipo,fuente,referencia,latitud,longitud,area_ha,detalles)
                         VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
                      (zona,v["tipo"],v["fuente"],v["referencia"],v["latitud"],v["longitud"],v["area_ha"] or None,v["detalles"] or None))

    def registrar_asistencia(self, inscripcion, valor):
        if valor not in ("Asistió","No asistió","Justificado"):
            raise ValueError("Selecciona un estado de asistencia.")
        with self.cursor_mysql() as cursor:
            self.verificar_gestion(cursor)
            cursor.execute("SELECT estado FROM inscripcion WHERE id_inscripcion=%s FOR UPDATE",(inscripcion,))
            registro = cursor.fetchone()
            if not registro or registro["estado"]!="Confirmada":
                raise ValueError("Selecciona una inscripción confirmada.")
            cursor.execute("UPDATE inscripcion SET asistencia=%s WHERE id_inscripcion=%s",(valor,inscripcion))

    def cambiar_inscripcion(self, actividad_id, voluntario_id, cancelar):
        with self.cursor_mysql() as cursor:
            cursor.execute("""SELECT v.id_voluntario FROM voluntario v JOIN usuario u ON u.id_usuario=v.id_usuario
                              WHERE v.id_voluntario=%s AND u.id_usuario=%s AND u.rol='Voluntario'
                              AND v.activo=1 AND u.activo=1 FOR UPDATE""", (voluntario_id,self.actor_id))
            if not cursor.fetchone():
                raise ValueError("La inscripción requiere tu propio perfil de voluntariado activo.")
            cursor.execute("SELECT estado, cupo FROM actividad WHERE id_actividad=%s FOR UPDATE", (actividad_id,))
            actividad = cursor.fetchone()
            if actividad is None:
                raise ValueError("La actividad ya no está disponible.")
            if cancelar:
                if actividad["estado"] not in ACTIVITY_STATES[:2]:
                    raise ValueError("La actividad ya cambió de etapa.")
                cursor.execute("""UPDATE inscripcion SET estado='Cancelada'
                                  WHERE id_actividad=%s AND id_voluntario=%s
                                    AND estado <> 'Cancelada'""", (actividad_id, voluntario_id))
                if not cursor.rowcount:
                    raise ValueError("No hay una inscripción vigente.")
                return

            cursor.execute("""SELECT v.activo FROM voluntario v JOIN usuario u ON v.id_usuario=u.id_usuario
                WHERE v.id_voluntario=%s AND u.activo=1 AND u.rol='Voluntario' FOR UPDATE""", (voluntario_id,))
            voluntario = cursor.fetchone()
            if not voluntario or voluntario["activo"] != 1 or actividad["estado"] != "Inscripciones abiertas":
                raise ValueError("La inscripción requiere un perfil activo y una actividad abierta.")
            cursor.execute("""SELECT estado FROM inscripcion
                              WHERE id_actividad=%s AND id_voluntario=%s""", (actividad_id, voluntario_id))
            anterior = cursor.fetchone()
            if anterior and anterior["estado"] != "Cancelada":
                raise ValueError("Ya estás inscrito en esta actividad.")
            cursor.execute("""SELECT COUNT(*) AS total FROM inscripcion WHERE id_actividad=%s
                              AND estado <> 'Cancelada'""", (actividad_id,))
            if cursor.fetchone()["total"] >= actividad["cupo"]:
                raise ValueError("La actividad ya no tiene cupos disponibles.")
            if anterior:
                cursor.execute("""UPDATE inscripcion SET estado='Confirmada', asistencia='Pendiente'
                                  WHERE id_actividad=%s AND id_voluntario=%s""", (actividad_id, voluntario_id))
            else:
                cursor.execute("""INSERT INTO inscripcion (id_actividad, id_voluntario) VALUES (%s,%s)""", (actividad_id, voluntario_id))


class ControladorVoltria:
    """Valida entradas, coordina la sesión y traduce errores del modelo."""

    LIMITES = {
        "nombre": 80, "apellido_paterno": 30, "apellido_materno": 30,
        "motivo": 200, "telefono": 20, "correo": 120, "municipio": 60,
        "disponibilidad": 120, "fuente":150, "referencia":150, "lugar": 150, "responsable": 80,
    }
    OPCIONALES = {"apellido_materno","area_ha","detalles"}

    def __init__(self, modelo):
        self.modelo = modelo
        self.limpiar_sesion()

    def cerrar_sesion(self):
        try:
            if self.cuenta_id is not None:
                self.modelo.anotar_evento(self.cuenta_id, "usuario", "CIERRE_SESION", "Cerró su sesión en VOLTRIA.")
        finally:
            self.limpiar_sesion()

    def limpiar_sesion(self):
        self.modelo.actor_id = None
        self.rol = self.usuario = self.cuenta_id = None
        self.datos = {}

    def abrir_sesion(self, cuenta_id):
        datos = self.modelo.cargar_datos(cuenta_id)
        self.cuenta_id = cuenta_id
        perfil = datos["voluntarios"].get(datos["usuario_id"], {})
        if datos["admin"]:
            self.rol = "Administrador"
        elif datos["cuenta"]["rol"] == "Coordinador":
            self.rol = "Coordinador"
        elif perfil.get("activo") and datos["cuenta"]["rol"] == "Voluntario":
            self.rol = "Voluntario"
        else:
            self.rol = "Usuario"
        self.usuario, self.datos = datos["usuario_id"], datos

    def actualizar(self):
        self.abrir_sesion(self.cuenta_id)

    def correo_valido(self, valor):
        local, arroba, dominio = valor.partition("@")
        return bool(local and arroba and "@" not in dominio and "." in dominio
                    and all(dominio.split(".")) and not any(c.isspace() for c in valor))

    def validar(self, valores):
        errores = {}
        limites = self.LIMITES | ({"nombre": 120} if "cupo" in valores else {})
        for campo, valor in valores.items():
            coordenada_opcional = "cupo" in valores and campo in ("latitud","longitud")
            if not valor and campo not in self.OPCIONALES and not coordenada_opcional:
                errores[campo] = "Este campo es obligatorio."
            elif campo in limites and len(valor) > limites[campo]:
                errores[campo] = f"Máximo {limites[campo]} caracteres."
        for campo in ("correo", "fecha_nacimiento", "fecha", "cupo", "clave", "confirmar_clave"):
            if campo not in valores or campo in errores:
                continue
            valor = valores[campo]
            if campo == "correo" and not self.correo_valido(valor):
                errores[campo] = "Escribe un correo válido."
            elif campo == "fecha_nacimiento":
                try:
                    fecha = date.fromisoformat(valor)
                    if fecha.isoformat() != valor:
                        raise ValueError
                    if fecha > date.today():
                        errores[campo] = "La fecha no puede ser futura."
                except ValueError:
                    errores[campo] = "Usa el formato AAAA-MM-DD."
            elif campo == "fecha":
                try:
                    leer_fecha_actividad(valor)
                except ValueError as error:
                    errores[campo] = str(error)
            elif campo == "cupo":
                try:
                    if not 1 <= int(valor) <= 2147483647:
                        raise ValueError
                except ValueError:
                    errores[campo] = "Ingresa un entero positivo válido."
            elif campo == "clave" and "confirmar_clave" in valores and not 8 <= len(valor) <= 128:
                errores[campo] = "Usa entre 8 y 128 caracteres."
            elif campo == "confirmar_clave" and valor != valores.get("clave"):
                errores[campo] = "Las contraseñas no coinciden."
        if "carnet_identidad" in valores and not re.fullmatch(r"[0-9]{6,8}", valores["carnet_identidad"]):
            errores["carnet_identidad"] = "Escribe un carnet de 6 a 8 dígitos."
        for campo,limite in (("latitud",90),("longitud",180),("area_ha",99999999)):
            if valores.get(campo):
                try:
                    n=Decimal(valores[campo])
                    minimo=0 if campo=="area_ha" else -limite
                    if not n.is_finite() or not minimo<=n<=limite:
                        raise InvalidOperation
                except InvalidOperation:
                    errores[campo]=f"Ingresa un número entre {0 if campo=='area_ha' else -limite} y {limite}."
        if "cupo" in valores and bool(valores.get("latitud")) != bool(valores.get("longitud")):
            errores["longitud" if valores.get("latitud") else "latitud"]="Completa ambas coordenadas o deja ambas en blanco."
        if set(valores)=={"zona"} and len(valores["zona"])>100:
            errores["zona"]="Máximo 100 caracteres."
        return errores

    def iniciar_sesion(self, correo, clave):
        campos = self.validar({"correo": correo, "clave": clave})
        if campos:
            return campos, ""
        try:
            usuario = self.modelo.autenticar(correo, clave)
            if usuario is None:
                return {"clave": "Correo o contraseña incorrectos."}, ""
            self.modelo.actor_id = usuario
            self.abrir_sesion(usuario)
            self.modelo.anotar_evento(usuario, "usuario", "INICIO_SESION", f"Inició sesión como {self.rol}.")
            self.modelo.actor_id = usuario
        except pymysql.MySQLError as error:
            self.limpiar_sesion()
            return {}, explicar_error_mysql(error)
        except ValueError as error:
            self.limpiar_sesion()
            return {}, str(error)
        return {}, ""

    def operar(self, operacion):
        try:
            operacion()
        except pymysql.IntegrityError as error:
            if error.args and error.args[0] == 1062:
                mensaje = str(error.args[-1])
                indice = mensaje.rsplit("'", 2)[-2].lower() if "'" in mensaje else ""
                for campo, etiqueta in (("carnet_identidad", "carnet"), ("telefono", "teléfono"), ("correo", "correo")):
                    if campo in indice:
                        return campo, f"Ya existe un voluntario con este {etiqueta}."
                return None, "Ya existe un registro con esos datos."
            return None, "La relación con otro registro ya no es válida."
        except pymysql.MySQLError as error:
            return None, explicar_error_mysql(error)
        except ValueError as error:
            mensaje = str(error)
            return "cupo" if "cupo no puede ser menor" in mensaje else None, mensaje
        return None, ""


DATOS_VOLUNTARIO = [
    ("nombre", "Nombre", ()), ("apellido_paterno", "Apellido paterno", ()),
    ("apellido_materno", "Apellido materno (opcional)", ()),
    ("fecha_nacimiento", "Nacimiento (AAAA-MM-DD)", ()),
    ("genero", "Género", ("Masculino", "Femenino", "Otro")),
    ("carnet_identidad", "Carnet de identidad", ()), ("telefono", "Teléfono", ()),
    ("correo", "Correo electrónico", ()), 
    ("disponibilidad", "Disponibilidad", ()),
]


class Voltria(tk.Tk):
    """Vista Tkinter con formularios y avisos en la ventana principal."""
    def __init__(self, modelo=None):
        super().__init__()
        self.controlador = ControladorVoltria(modelo if modelo is not None else ModeloVoltria())
        self.modelo = self.controlador.modelo
        self.title("VOLTRIA | Voluntariado ambiental")
        self.geometry("1100x700")
        self.minsize(850, 540)
        self.estado_ventana = tk.StringVar()
        self.base = ttk.Frame(self)
        self.base.pack(fill="both", expand=True)
        self.contenido = self.base
        self.protocol("WM_DELETE_WINDOW", self.cerrar_ventana)
        self.configurar_estilos()
        self.salir()


    def configurar_estilos(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        estilo.configure(".", font=("Arial", 11), background="#f6f7f3", foreground="#233a32")
        estilo.configure("TButton", padding=(12, 7), background="#ffffff", bordercolor="#c9d6ce", relief="flat")
        estilo.map("TButton", background=[("active", "#e6efe8")])
        estilo.configure("Primary.TButton", background=GREEN, foreground="white", bordercolor=GREEN,
                         font=("Arial", 10, "bold"), padding=(13, 8))
        estilo.map("Primary.TButton", background=[("active", "#206e51")], foreground=[("active", "white")])
        estilo.configure("Title.TLabel", font=("Arial", 21, "bold"), foreground="#183a2d")
        estilo.configure("TEntry", padding=(7, 5), fieldbackground="white")
        estilo.configure("TCombobox", padding=(6, 4))
        estilo.configure("Treeview", background="white", fieldbackground="white", rowheight=40,
                         bordercolor="#d5dfd6", borderwidth=1)
        estilo.configure("Treeview.Heading", background="#e3ebe2", padding=(6, 8), relief="flat",
                         foreground="#294337", font=("Arial", 10, "bold"))
        estilo.map("Treeview", background=[("selected", "#d4eadc")], foreground=[("selected", "#173f30")])
        estilo.configure("Card.TFrame", background="white")
        estilo.configure("Card.TLabel", background="white")
        estilo.configure("Link.TButton", background="white", foreground=GREEN, borderwidth=0)
        estilo.configure("Error.TLabel", background="white", foreground=RED, font=("Arial", 10))

    def cabecera(self):
        acento = {"Coordinador":"#23526a","Voluntario":"#316849","Usuario":"#285e55"}.get(self.controlador.rol,GREEN)
        barra = tk.Frame(self.base, bg=acento, padx=20, pady=10)
        barra.pack(fill="x")
        marca = tk.Canvas(barra, width=30, height=36, bg=acento, highlightthickness=0)
        marca.pack(side="left")
        marca.create_polygon(3,27, 5,16, 10,10, 26,5, 24,16, 18,24, 9,27,
                             outline="#bfe5bd", fill="", smooth=True, width=2)
        marca.create_line(2,31, 9,23, 20,12, fill="#bfe5bd", width=2, smooth=True)
        tk.Label(barra, text="VOLTRIA", font=("Arial", 17, "bold"), bg=acento, fg="white").pack(side="left", padx=6)
        if self.controlador.rol:
            cuenta = tk.Menubutton(barra, text=f"{self.obtener_perfil()['nombre']}  ·  {self.controlador.rol}   ▾",
                font=("Arial", 10, "bold"), bg=acento, fg="white", activebackground="#23654f",
                activeforeground="white", relief="flat", highlightthickness=1, highlightbackground="#72a38c",
                padx=10, pady=5, cursor="hand2")
            cuenta.pack(side="right")
            menu = tk.Menu(cuenta, tearoff=False)
            menu.add_command(label="Mi perfil", command=self.editar_perfil)
            if self.es_admin():
                menu.add_command(label="Crear cuenta de coordinación", command=lambda: self.crear_cuenta(coordinador=True))
            menu.add_command(label="Actualizar datos", command=self.actualizar)
            menu.add_separator()
            menu.add_command(label="Cerrar sesión", command=self.salir)
            cuenta.configure(menu=menu)

    def es_admin(self):
        return self.controlador.rol == "Administrador"

    def gestiona_jornadas(self):
        return self.controlador.rol in ("Administrador","Coordinador")

    def obtener_perfil(self):
        return self.controlador.datos["voluntarios"].get(self.controlador.usuario, self.controlador.datos["cuenta"])

    def aviso(self, texto, error=True, campo=None):
        if campo in self.errores_formulario:
            self.errores_formulario[campo].set(texto)
        elif self.aviso_formulario is not None:
            self.aviso_formulario.set(texto)
        elif self.etiqueta_estado is not None:
            self.etiqueta_estado.configure(foreground=RED if error else GREEN)
            self.estado_ventana.set(texto)

    def operar(self, operacion, mensaje):
        campo, problema = self.controlador.operar(operacion)
        if problema:
            self.aviso(problema, campo=campo)
            return False
        if self.controlador.rol is not None:
            self.actualizar(mensaje)
        return True

    def actualizar(self, mensaje="Datos actualizados."):
        pestana = self.pestana_actual()
        try:
            self.controlador.actualizar()
        except ValueError as problema:
            self.salir(mensaje=str(problema))
            return
        except pymysql.MySQLError as error:
            self.volver(pestana)
            prefijo = "El cambio se guardó. " if mensaje != "Datos actualizados." else ""
            self.aviso(prefijo + explicar_error_mysql(error))
            return
        self.volver(pestana)
        self.aviso(mensaje, error=False)

    def limpiar(self):
        self.errores_formulario = {}
        self.aviso_formulario = None
        self.etiqueta_estado = None
        self.estado_ventana.set("")
        self.contenido = self.base
        for control in self.base.winfo_children():
            control.destroy()

    def pestana_actual(self):
        return self.pestana_origen

    def volver(self, pestana):
        if self.controlador.rol is None:
            self.salir()
        else:
            self.mostrar_panel(pestana)

    def cerrar_ventana(self):
        try:
            self.controlador.cerrar_sesion()
        except (pymysql.MySQLError, ValueError):
            pass
        finally:
            self.destroy()

    def salir(self, correo="", mensaje=""):
        error_cierre = ""
        try:
            self.controlador.cerrar_sesion()
        except (pymysql.MySQLError, ValueError):
            error_cierre = "Sesión cerrada en este equipo. No se pudo guardar el cierre en la bitácora."
        self.pestana_origen = ""
        self.limpiar()
        self.cabecera()
        tarjeta = tk.Frame(self.base, bg="white", highlightthickness=1, highlightbackground="#d4ddd2")
        tarjeta.place(relx=.5, rely=.53, anchor="center")
        centro = ttk.Frame(tarjeta, padding=(30, 23), style="Card.TFrame")
        centro.pack()
        ttk.Label(centro, text="Iniciar sesión", style="Card.TLabel",
                  font=("Arial", 21, "bold")).pack(pady=(0, 20))
        entradas = {}
        for campo, etiqueta in (("correo", "Correo electrónico"), ("clave", "Contraseña")):
            ttk.Label(centro, text=etiqueta, style="Card.TLabel").pack(anchor="w")
            entrada = ttk.Entry(centro, width=42, show="•" if campo == "clave" else "")
            if campo == "correo":
                entrada.insert(0, correo)
            entrada.pack(fill="x", pady=(3, 0))
            entradas[campo] = entrada
            error = tk.StringVar()
            self.errores_formulario[campo] = error
            ttk.Label(centro, textvariable=error, style="Error.TLabel", wraplength=335).pack(anchor="w", pady=(0, 7))
            entrada.bind("<KeyRelease>", lambda _, aviso=error: aviso.set(""))

        def acceder():
            campos, aviso = self.controlador.iniciar_sesion(entradas["correo"].get().strip(), entradas["clave"].get())
            for nombre, variable in self.errores_formulario.items():
                variable.set(campos.get(nombre, ""))
            self.aviso(aviso)
            if not campos and not aviso:
                self.mostrar_panel()
            elif campos:
                entradas[next(iter(campos))].focus_set()

        ttk.Button(centro, text="Iniciar sesión", style="Primary.TButton", command=acceder).pack(fill="x")
        ttk.Button(centro, text="Regístrate", style="Link.TButton", command=self.crear_cuenta).pack(fill="x", pady=7)
        self.aviso_formulario = tk.StringVar()
        ttk.Label(centro, textvariable=self.aviso_formulario, style="Error.TLabel", wraplength=335).pack(anchor="w")
        if error_cierre:
            self.aviso(error_cierre)
        if mensaje:
            ttk.Label(centro, text=mensaje, style="Card.TLabel", foreground=GREEN, wraplength=335).pack(pady=(8, 0))
        entradas["correo"].bind("<Return>", lambda _: entradas["clave"].focus_set())
        entradas["clave"].bind("<Return>", lambda _: acceder())
        entradas["clave" if correo else "correo"].focus_set()

    def crear_cuenta(self, coordinador=False):
        if coordinador and not self.es_admin():
            return
        campos = [campo for campo in DATOS_VOLUNTARIO if campo[0] in ("nombre", "apellido_paterno", "apellido_materno", "genero", "correo")] + [
            ("clave", "Contraseña (mínimo 8 caracteres)", ()),
            ("confirmar_clave", "Confirmar contraseña", ()),
        ]

        def guardar(valores):
            if coordinador:
                return self.operar(lambda: self.modelo.registrar_coordinador(valores), "Cuenta de coordinación creada.")
            if not self.operar(lambda: self.modelo.registrar_usuario(valores), ""):
                return False
            self.salir(valores["correo"], "Registro completado. Inicia sesión con tu contraseña.")
            return True

        self.formulario("Nueva cuenta de coordinación" if coordinador else "Regístrate", campos, {},
                        guardar, texto_guardar="Crear cuenta" if coordinador else "Registrarme")

    def mostrar_panel(self, seleccion="", actividad=None):
        vistas = {"Inicio": lambda: self.ver_inicio(publico=True), "Capacitaciones": self.ver_actividades}
        if self.es_admin():
            vistas.update({"Solicitudes": self.ver_solicitudes, "Voluntarios": self.ver_voluntarios,
                          "Asistencia": lambda: self.ver_asistencia(actividad), "Zonas y alertas": self.ver_alertas, "Reportes": self.ver_resumen, "Bitácora": self.ver_bitacora,
                          "Estadísticas": lambda: self.ver_inicio(publico=False)})
        elif self.controlador.rol == "Coordinador":
            vistas["Agenda"] = self.ver_agenda
            vistas["Asistencia"] = lambda: self.ver_asistencia(actividad)
        elif self.controlador.rol == "Voluntario":
            vistas["Mi voluntariado"] = self.ver_agenda
            vistas["Mis inscripciones"] = lambda: self.ver_actividades(personales=True)
        else:
            vistas["Mi solicitud"] = self.ver_solicitudes
        vistas["Mapa"] = self.ver_mapa
        for secundaria in ("Estadísticas", "Agenda", "Mi voluntariado"):
            if secundaria in vistas:
                vistas = {"Inicio": vistas["Inicio"], secundaria: vistas[secundaria], **{k:v for k,v in vistas.items() if k not in ("Inicio", secundaria)}}
                break
        actual = seleccion if seleccion in vistas else "Inicio"
        self.pestana_origen = actual
        self.limpiar()
        self.cabecera()
        lateral = tk.Frame(self.base, bg="#eef2eb", width=172, padx=9, pady=22)
        lateral.pack(side="left", fill="y")
        lateral.pack_propagate(False)
        for nombre in vistas:
            elegido = nombre == actual
            tk.Button(lateral, text=nombre, anchor="w", padx=12, pady=6, relief="flat", bd=0,
                      font=("Arial", 10, "bold" if elegido else "normal"), cursor="hand2",
                      bg=GREEN if elegido else "#eef2eb", fg="white" if elegido else "#2f473b",
                      activebackground="#cedfd2", command=lambda n=nombre: self.consultar_pestana(n)
                      ).pack(fill="x", pady=2)
        self.contenido = ttk.Frame(self.base, padding=(20, 18))
        self.contenido.pack(side="left", fill="both", expand=True)
        self.etiqueta_estado = ttk.Label(self.contenido, textvariable=self.estado_ventana, foreground=GREEN)
        self.etiqueta_estado.pack(side="bottom", fill="x")
        vistas[actual]()

    def ver_inicio(self, publico=False):
        es_admin = self.es_admin() and not publico
        pagina = self.pagina("Inicio")
        cab = ttk.Frame(pagina)
        cab.pack(fill="x")
        ttk.Label(cab, text="Estadísticas de voluntariado" if es_admin else "Panorama ambiental",
                  style="Title.TLabel").pack(side="left")
        datos = self.controlador.datos
        actividades = datos["actividades"] if es_admin else {}
        anios = sorted({str(a["fecha"])[:4] for a in actividades.values()}, reverse=True)
        # En la base de demostración el archivo histórico completo corresponde a 2025.
        inicial = next(iter(anios), str(date.today().year))
        anio = tk.StringVar(value=inicial)
        zona = tk.StringVar(value="Todas las zonas")
        if es_admin:
            for variable, opciones, ancho in ((anio, anios or [inicial], 6),
                                              (zona, ["Todas las zonas", *sorted(set(a["zona"] for a in actividades.values()))], 19)):
                filtro = ttk.Combobox(cab, textvariable=variable, values=opciones,
                                      state="readonly", width=ancho)
                filtro.pack(side="right", padx=3)
                filtro.bind("<<ComboboxSelected>>", lambda _: actualizar())
        if not es_admin and self.controlador.rol != "Usuario":
            destino = {"Administrador":"Estadísticas", "Coordinador":"Agenda", "Voluntario":"Mi voluntariado"}[self.controlador.rol]
            ttk.Button(cab, text=destino, style="Primary.TButton", command=lambda: self.consultar_pestana(destino)).pack(side="right")
        if self.controlador.rol == "Usuario":
            solicitudes = datos["solicitudes"]
            estado = solicitudes[0]["estado"] if solicitudes else None
            disponible = estado in (None,"Rechazada")
            ttk.Button(cab, text="Solicitar voluntariado" if disponible else "Mi solicitud · " + estado,
                       style="Primary.TButton", command=self.solicitar_ingreso if disponible else
                       lambda: self.consultar_pestana("Mi solicitud")).pack(side="right")
        titulo = "Registros de VOLTRIA · Base de demostración · Por fecha de capacitación" if es_admin else "Superficie quemada en Bolivia · Enero a septiembre de 2024"
        ttk.Label(pagina, text=titulo).pack(anchor="w", pady=(3, 12))
        tarjetas = tk.Frame(pagina, bg="#f6f7f3")
        tarjetas.pack(fill="x")
        cuerpo = tk.Frame(pagina, bg="#f6f7f3")
        cuerpo.pack(fill="both", expand=True, pady=(13, 8))
        cuerpo.columnconfigure(0, weight=3, uniform="panel")
        cuerpo.columnconfigure(1, weight=2, uniform="panel")
        cuerpo.rowconfigure(0, weight=1)
        def bloque(col, nombre, subtitulo):
            f = tk.Frame(cuerpo, bg="white", padx=12, pady=11, highlightthickness=1, highlightbackground="#d4dfd9")
            f.grid(row=0, column=col, sticky="nsew", padx=(0, 8) if col==0 else 0)
            tk.Label(f, text=nombre, bg="white", fg=GREEN, font=("Arial", 13, "bold")).pack(anchor="w")
            tk.Label(f, text=subtitulo, bg="white", fg="#495e59", font=("Arial", 9)).pack(anchor="w")
            lienzo = tk.Canvas(f, bg="white", width=100, height=100, highlightthickness=0)
            lienzo.pack(fill="both", expand=True, pady=(6,0))
            return lienzo
        graf = bloque(0, "Participación mensual" if es_admin else "Área quemada por mes",
                      "Inscripciones y asistencias" if es_admin else "Miles de hectáreas · Serie histórica 2024")
        mapa = bloque(1, "Territorio del proyecto", "San Ignacio de Velasco · Santa Cruz")
        leyenda = tk.Frame(pagina, bg="#f6f7f3")
        leyenda.pack(fill="x")
        def numeros():
            etiquetas, series = contenido_grafica()
            texto = "\n".join(f"{mes}     " + "     ".join(f"{nombre}: {valores[i]:,}".replace(",", ".") for nombre, color, valores in series)
                               for i, mes in enumerate(etiquetas))
            self.ver_detalle("Valores mensuales · " + (anio.get() if es_admin else "2024"), texto)
        ttk.Button(leyenda, text="Ver cifras", command=numeros).pack(side="right")
        if es_admin:
            ttk.Button(leyenda,text="Crear coordinador",command=lambda: self.crear_cuenta(coordinador=True)).pack(side="right",padx=4)
        fuente = ("Fuente: VOLTRIA · Conteo por fecha de capacitación." if es_admin else
                  "Fuente: Fundación TIERRA (2024), p. 2 · Corte al 30 de septiembre.")
        tk.Label(leyenda, text=fuente, bg="#f6f7f3", fg="#496055", font=("Arial",9),
                 anchor="w", wraplength=460, justify="left").pack(side="left")
        def contenido_grafica():
            if not es_admin:
                return MESES[:9], [("Área quemada", "#14755c", AREA_2024)]
            ids = {i for i,a in actividades.items() if str(a["fecha"])[:4]==anio.get()
                   and (zona.get()=="Todas las zonas" or zona.get()==a["zona"])}
            inscritos, asistentes = [0]*12, [0]*12
            for r in datos["registros"]:
                if r["id_actividad"] in ids and r["estado"]=="Confirmada":
                    mes = int(str(actividades[r["id_actividad"]]["fecha"])[5:7])-1
                    inscritos[mes] += 1
                    asistentes[mes] += int(r["asistencia"]=="Asistió")
            return MESES, [("Confirmadas", "#14755c", inscritos), ("Asistencias", "#976014", asistentes)]
        def redibujar(evento=None):
            etiquetas, series = contenido_grafica()
            dibujar_serie(graf, etiquetas, series)
        def actualizar():
            for hijo in tarjetas.winfo_children():
                hijo.destroy()
            if es_admin:
                _, series = contenido_grafica()
                i, a = (sum(serie[2]) for serie in series)
                total = sum(str(f["fecha"])[:4]==anio.get() and (zona.get()=="Todas las zonas" or zona.get()==f["zona"]) for f in actividades.values())
                resumen = [("Capacitaciones", str(total)), ("Confirmadas", str(i)), ("Asistencias", str(a))]
            else:
                resumen = [("Bolivia · ha quemadas", "10.125.400"), ("Santa Cruz · ha (68 %)", "6.916.700"), ("Mes con mayor área", "Septiembre")]
            self.tarjetas_indicadores(tarjetas,resumen)
            redibujar()
        graf.bind("<Configure>", redibujar)
        if TkinterMapView is not None:
            padre = mapa.master
            mapa.destroy()
            mini = TkinterMapView(padre, corner_radius=0, height=170)
            mini.pack(fill="both", expand=True)
            mini.set_position(-16.378, -60.965)
            mini.set_zoom(12)
            ttk.Label(padre, text="© OpenStreetMap contributors", style="Card.TLabel").pack(anchor="w")
            ttk.Button(padre, text="Explorar zonas", command=lambda: self.consultar_pestana("Mapa")).pack(fill="x")
        else:
            mapa.bind("<Configure>", lambda _: dibujar_mapa(mapa))
            mapa.bind("<Button-1>", lambda _: self.consultar_pestana("Mapa"))
            mapa.configure(cursor="hand2")
        actualizar()

    def ver_agenda(self):
        datos = self.controlador.datos
        coordina = self.controlador.rol == "Coordinador"
        pagina = self.pagina("Inicio")
        ttk.Label(pagina, text="Agenda de coordinación" if coordina else "Mi voluntariado",
                  style="Title.TLabel").pack(anchor="w")
        descripcion = ("Programación, cupos y asistencia · San Ignacio de Velasco" if coordina else
                       "Tus inscripciones y asistencias · San Ignacio de Velasco")
        ttk.Label(pagina, text=descripcion).pack(anchor="w", pady=(1,14))
        actividades = datos["actividades"]
        confirmadas = [r for r in datos["registros"] if r["estado"] == "Confirmada"]
        abiertas = [a for a in actividades.values() if a["estado"] == "Inscripciones abiertas"]
        if coordina:
            activas = [a for a in actividades.values() if a["estado"] in ACTIVITY_STATES[:3]]
            pendientes = sum(r["asistencia"] == "Pendiente" and
                             actividades[r["id_actividad"]]["estado"] in ("En curso","Finalizada") for r in confirmadas)
            tarjetas = [("Inscripciones abiertas", len(abiertas)), ("Cupos disponibles", sum(max(0,a["cupo"]-a["inscritos"]) for a in abiertas)),
                        ("Asistencias por marcar", pendientes)]
            filas = [(a["id_actividad"],(a["nombre"], str(a["fecha"])[:16], a["zona"], a["estado"]), a["estado"])
                     for a in activas]
            columnas = [("Capacitación",205),("Fecha y hora",126),("Zona",104),("Estado",136)]
        else:
            tarjetas = [("Mis confirmadas", len(confirmadas)), ("Mis asistencias", sum(r["asistencia"]=="Asistió" for r in confirmadas)),
                        ("Oferta con cupo", sum(a["cupo"]>a["inscritos"] for a in abiertas))]
            filas = []
            for r in sorted(datos["registros"], key=lambda r: actividades[r["id_actividad"]]["fecha"], reverse=True):
                a = actividades[r["id_actividad"]]
                asistencia = r["asistencia"] if r["estado"]=="Confirmada" else "—"
                filas.append((r["id_inscripcion"],(a["nombre"], str(a["fecha"])[:10],r["estado"],asistencia),r["estado"]))
            columnas = [("Capacitación",215),("Fecha",96),("Inscripción",106),("Asistencia",106)]
        banda=tk.Frame(pagina,bg="#f6f7f3")
        banda.pack(fill="x",pady=(0,18))
        self.tarjetas_indicadores(banda,tarjetas)
        herramientas=ttk.Frame(pagina)
        herramientas.pack(fill="x")
        ttk.Label(herramientas,text="Jornadas por realizar" if coordina else "Mi historial",
                  font=("Arial",14,"bold"),foreground=GREEN).pack(side="left")
        etiqueta = "Programar capacitación" if coordina else "Buscar capacitaciones"
        accion = self.editar_actividad if coordina else lambda: self.consultar_pestana("Capacitaciones")
        ttk.Button(herramientas,text=etiqueta,style="Primary.TButton",command=accion).pack(side="right")
        if filas:
            self.tabla(pagina,columnas,filas)
        else:
            ttk.Label(pagina, text="Aún no hay jornadas en esta agenda." if coordina else
                      "Tu historial aparecerá aquí cuando te inscribas en una capacitación.").pack(anchor="w",pady=20)

    def tarjetas_indicadores(self, marco, indicadores):
        paleta = [("#dceee4","#12563c"),("#e0ebf3","#245372"),("#f5ead7","#714a14")]
        for i,(titulo,valor) in enumerate(indicadores):
            bg,fg = paleta[i % len(paleta)]
            marco.columnconfigure(i,weight=1,uniform="indicador")
            caja=tk.Frame(marco,bg=bg,padx=12,pady=10)
            caja.grid(row=0,column=i,sticky="nsew",padx=(0,7) if i<len(indicadores)-1 else 0)
            tk.Label(caja,text=titulo,bg=bg,fg=fg,font=("Arial",9),anchor="w").pack(fill="x")
            tk.Label(caja,text=str(valor),bg=bg,fg=fg,font=("Arial",18,"bold"),anchor="w").pack(fill="x")

    def ver_mapa(self):
        pagina = self.pagina("Mapa")
        ttk.Label(pagina, text="Mapa interactivo · San Ignacio de Velasco", style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina, text="Santa Cruz, Bolivia · Explora calles y ubicaciones registradas").pack(anchor="w")
        puntos = []
        if self.controlador.rol != "Usuario":
            try:
                puntos = self.modelo.puntos_mapa()
            except (ValueError, pymysql.MySQLError) as exc:
                self.aviso(explicar_error_mysql(exc) if isinstance(exc, pymysql.MySQLError) else str(exc))
        centro = (-16.378, -60.965)
        barra = ttk.Frame(pagina)
        barra.pack(fill="x", pady=6)
        zona = tk.StringVar(value="Todas las zonas")
        capa = tk.StringVar(value="Todas las capas")
        zonas = sorted({p["zona"] for p in puntos})
        for variable, opciones in [(zona, ["Todas las zonas", *zonas])] + ([(capa, ["Todas las capas", "Alerta", "Capacitación"])] if self.gestiona_jornadas() else []):
            selector = ttk.Combobox(barra, textvariable=variable, values=opciones, state="readonly", width=19)
            selector.pack(side="left", padx=3)
            selector.bind("<<ComboboxSelected>>", lambda _: pintar())
        estado = tk.StringVar()
        detalle = tk.StringVar()
        seleccionados = []
        mapa = None
        if TkinterMapView is not None:
            mapa = TkinterMapView(pagina, corner_radius=0, height=250)
            mapa.pack(fill="both", expand=True, pady=4)
            mapa.set_position(*centro)
            mapa.set_zoom(13)
        else:
            ttk.Label(pagina, text="Instala tkintermapview para ver el mapa integrado. Puedes usar Google Maps mientras tanto.", wraplength=600).pack(fill="both", expand=True, pady=12)
        ttk.Label(pagina, text="© OpenStreetMap contributors · openstreetmap.org/copyright").pack(anchor="w")
        ttk.Label(pagina, textvariable=estado).pack(anchor="w")
        lista = tk.Listbox(pagina, height=3, exportselection=False)
        lista.pack(fill="x", pady=3)
        ttk.Label(pagina, textvariable=detalle, wraplength=640).pack(anchor="w")
        acciones = ttk.Frame(pagina)
        acciones.pack(fill="x", pady=3)
        def actual():
            sel = lista.curselection()
            return seleccionados[sel[0]] if sel else None
        def coordenadas(p):
            return (float(p["latitud"]), float(p["longitud"])) if p and p["latitud"] is not None and p["longitud"] is not None else None
        def google(ruta=False):
            p = actual()
            coords = coordenadas(p)
            destino = ",".join(map(str, coords)) if coords else "San Ignacio de Velasco, Santa Cruz, Bolivia"
            base = "https://www.google.com/maps/dir/?" if ruta else "https://www.google.com/maps/search/?"
            webbrowser.open(base + urlencode({"api": 1, "destination" if ruta else "query": destino}))
        def seleccionar(evento=None, centrar=True):
            p = actual()
            if not p:
                detalle.set("")
                return
            coords = coordenadas(p)
            detalle.set(f'{p["zona"]} · {p["estado"]} · {p["referencia"]} · ' + (str(coords) if coords else "Sin coordenadas"))
            if mapa and coords and centrar:
                mapa.set_position(*coords)
                mapa.set_zoom(16)
        lista.bind("<<ListboxSelect>>", seleccionar)
        def marcar(i):
            lista.selection_clear(0, "end")
            lista.selection_set(i)
            lista.see(i)
            seleccionar(centrar=False)
        def pintar():
            seleccionados[:] = [p for p in puntos if (zona.get()=="Todas las zonas" or p["zona"]==zona.get()) and (capa.get()=="Todas las capas" or p["capa"]==capa.get())]
            lista.delete(0, "end")
            detalle.set("")
            if mapa:
                mapa.delete_all_marker()
            ubicados = []
            for i,p in enumerate(seleccionados):
                coords = coordenadas(p)
                lista.insert("end", f'{p["capa"]} · {p["zona"]} · {p["titulo"]}' + ("" if coords else " (sin ubicación)"))
                if coords:
                    ubicados.append(coords)
                    if mapa:
                        color = "#a65c12" if p["capa"]=="Alerta" else "#28714e"
                        mapa.set_marker(*coords, text=p["titulo"], marker_color_circle=color, marker_color_outside=color, command=lambda _, i=i: marcar(i))
            estado.set(f"{len(ubicados)} puntos ubicados · {len(seleccionados)-len(ubicados)} sin coordenadas | Verde: capacitación · Ámbar: alerta")
            if mapa:
                if len(set(ubicados)) > 1:
                    lat, lon = zip(*ubicados)
                    mapa.fit_bounding_box((max(lat)+.002,min(lon)-.002),(min(lat)-.002,max(lon)+.002))
                elif ubicados:
                    mapa.set_position(*ubicados[0]); mapa.set_zoom(15)
                else:
                    mapa.set_position(*centro); mapa.set_zoom(13)
        def reiniciar():
            zona.set("Todas las zonas"); capa.set("Todas las capas"); pintar()
            if mapa:
                mapa.set_position(*centro); mapa.set_zoom(13)
        ttk.Button(acciones, text="San Ignacio", command=reiniciar).pack(side="left")
        ttk.Button(acciones, text="Google Maps", command=google).pack(side="left", padx=3)
        def editar():
            p = actual()
            if not p: return
            if p["capa"] == "Capacitación":
                self.editar_actividad(p["codigo"])
            elif self.es_admin():
                self.formulario("Editar coordenadas de alerta", [("latitud","Latitud (°)",()),("longitud","Longitud (°)",())], p,
                    lambda v:self.operar(lambda:self.modelo.mover_alerta(p["codigo"],v["latitud"],v["longitud"],(p["latitud"],p["longitud"])),"Ubicación de alerta actualizada."))
            else:
                self.aviso("La edición de alertas corresponde a administración.")
        if self.gestiona_jornadas():
            ttk.Button(acciones,text="Editar punto",command=editar).pack(side="right")
        pintar()

    def ver_bitacora(self):
        if not self.es_admin():
            return
        pagina = self.pagina("Bitácora")
        ttk.Label(pagina, text="Bitácora de operaciones", style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina, text="Últimos 200 eventos · Selecciona un evento para leer el detalle.").pack(anchor="w")
        filtros=ttk.Frame(pagina)
        filtros.pack(fill="x",pady=4)
        ttk.Label(filtros,text="Persona, acción o registro").pack(side="left")
        texto=ttk.Entry(filtros,width=25)
        texto.pack(side="left",padx=6)
        detalle = tk.StringVar()
        tk.Label(pagina, textvariable=detalle, anchor="w", justify="left", wraplength=610,
                 bg="#e4efe8", fg=GREEN, padx=12, pady=10).pack(side="bottom", fill="x")
        tabla = self.tabla(pagina,[("Fecha y hora",145),("Persona",150),("Rol",80),("Operación",115),("Tabla",95)],[])
        por_id = {}
        def filtrar(evento=None):
            try:
                registros=self.modelo.leer_bitacora(texto.get().strip())
            except (ValueError,pymysql.MySQLError) as exc:
                self.aviso(explicar_error_mysql(exc) if isinstance(exc,pymysql.MySQLError) else str(exc))
                return
            tabla.delete(*tabla.get_children());por_id.clear()
            for r in registros:
                por_id[r["id_bitacora"]]=r
                tabla.insert("","end",iid=str(r["id_bitacora"]),values=(r["fecha_creacion"],r["quien"],r["rol"],r["operacion"],r["tabla_afectada"]))
            if registros: tabla.selection_set(str(registros[0]["id_bitacora"]))
            seleccionar()
        def seleccionar(evento=None):
            if tabla.selection():
                r = por_id[int(tabla.selection()[0])]
                detalle.set(f'Evento #{r["id_bitacora"]} · {r["quien"]} · {r["rol"]} · {r["origen"]}\n{r["detalle"]}')
            else:
                detalle.set("Sin eventos para esta búsqueda.")
        tabla.bind("<<TreeviewSelect>>",seleccionar)
        texto.bind("<Return>",filtrar)
        ttk.Button(filtros,text="Buscar",command=filtrar).pack(side="left")
        filtrar()

    def consultar_pestana(self, nombre):
        tablas = {"Mapa":"actividad", "Estadísticas":"inscripcion", "Agenda":"actividad", "Mi voluntariado":"inscripcion", "Inicio":"actividad", "Bitácora":"bitacora", "Capacitaciones": "actividad", "Solicitudes": "solicitud", "Voluntarios": "voluntario",
                  "Asistencia": "inscripcion", "Zonas y alertas": "alerta", "Reportes": "inscripcion",
                  "Mis inscripciones": "inscripcion", "Mi solicitud": "solicitud"}
        self.mostrar_panel(nombre)
        try:
            self.modelo.anotar_evento(self.controlador.cuenta_id, tablas[nombre], "CONSULTA",
                                      f"Consultó la sección {nombre}.")
        except pymysql.MySQLError as error:
            self.aviso(explicar_error_mysql(error))

    def pagina(self, nombre):
        pagina = ttk.Frame(self.contenido)
        pagina.pack(fill="both", expand=True)
        return pagina

    def solicitar_ingreso(self):
        if self.controlador.rol != "Usuario":
            return
        campos = [c for c in DATOS_VOLUNTARIO if c[0] in
                  ("fecha_nacimiento", "carnet_identidad", "disponibilidad", "telefono")]
        campos.append(("motivo", "Motivo de la solicitud", ()))
        self.formulario("Solicitud de voluntariado", campos, self.obtener_perfil(),
            lambda v: self.operar(lambda: self.modelo.solicitar_ingreso(self.controlador.cuenta_id, v),
                                  "Solicitud enviada. Puedes consultar su estado en Mi solicitud."),
            texto_guardar="Enviar solicitud")

    def tabla(self, padre, columnas, filas, compacta=False):
        marco = ttk.Frame(padre)
        marco.pack(fill="x" if compacta else "both", expand=not compacta, pady=(10, 0))
        tabla = ttk.Treeview(marco, columns=[titulo for titulo, _ in columnas], show="headings", selectmode="browse")
        scrollbar = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
        tabla.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        tabla.pack(side="left", fill="both", expand=True)
        for titulo, ancho in columnas:
            tabla.heading(titulo, text=titulo, anchor="w")
            tabla.column(titulo, width=ancho, minwidth=45, anchor="w")
        tabla.tag_configure("alterna", background="#f4f8f3")
        for n, (fila_id, valores, estado) in enumerate(filas):
            tabla.insert("", "end", iid=str(fila_id), values=valores, tags=(estado, "alterna") if n % 2 else (estado,))
        for estado, color in {"Activo": "#23704a", "Pendiente": "#81541c", "Inactivo": "#616970", "Confirmada":"#20613e", "Aprobada":"#20613e",
                              "Rechazada":"#972e35", "Verificada":"#20613e", "Inactiva":"#616970", "Activa":"#20613e",
                              "Próximamente": "#2b5d87", "Inscripciones abiertas": "#23704a",
                              "En curso": "#81541c", "Finalizada": "#616970", "Cancelada": "#a02a26"}.items():
            tabla.tag_configure(estado, foreground=color)
        if tabla.get_children():
            tabla.selection_set(tabla.get_children()[0])
        return tabla

    def seleccionado(self, tabla):
        seleccion = tabla.selection()
        if not seleccion:
            self.aviso("Selecciona una fila.")
            return None
        return int(seleccion[0])

    def ver_voluntarios(self):
        pagina = self.pagina("Voluntarios")
        barra = ttk.Frame(pagina)
        barra.pack(fill="x")
        ttk.Label(barra, text="Registro de voluntarios", style="Title.TLabel").pack(side="left")
        
        filas = [(k, (v["nombre_completo"], v["correo"], v["carnet_identidad"], v["estado"]), v["estado"])
                 for k, v in self.controlador.datos["voluntarios"].items()]
        tabla = self.tabla(pagina, [("Nombre", 200), ("Correo", 255), ("Carnet", 100), ("Estado", 105)], filas)

        def editar():
            registro = self.seleccionado(tabla)
            if registro:
                self.editar_voluntario(registro)

        ttk.Button(barra, text="Editar seleccionado", command=editar).pack(side="right", padx=6)
        tabla.bind("<Double-1>", lambda evento: editar() if tabla.identify_row(evento.y) else None)

    def ver_actividades(self, personales=False):
        pagina = self.pagina("Capacitaciones")
        titulo = "Mis inscripciones" if personales else "Gestión de capacitaciones" if self.gestiona_jornadas() else "Capacitaciones disponibles"
        ttk.Label(pagina, text=titulo, style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina, text="San Ignacio de Velasco · Santa Cruz", foreground="#5b7063").pack(anchor="w", pady=(3, 14))
        barra = ttk.Frame(pagina)
        barra.pack(fill="x")
        zona = tk.StringVar(value="Todas")
        ttk.Label(barra, text="Zona").pack(side="left", padx=(0, 7))
        filtro = ttk.Combobox(barra, textvariable=zona, values=("Todas", *self.controlador.datos["zonas"].values()),
                              state="readonly", width=20)
        filtro.pack(side="left")
        if self.gestiona_jornadas():
            ttk.Button(barra, text="Nueva capacitación", style="Primary.TButton",
                       command=self.editar_actividad).pack(side="right")
        pie = ttk.Frame(pagina)
        columnas = [("Capacitación", 224), ("Zona", 108)]
        if personales:
            columnas += [("Inscripción", 94), ("Asistencia", 92)]
        elif self.gestiona_jornadas():
            columnas += [("Cupos", 52), ("Inscritos", 67), ("Estado", 137)]
        else:
            columnas += [("Fecha", 125), ("Disponibles", 83), ("Estado", 141)]
        tabla = self.tabla(pagina, columnas, [], compacta=True)
        pie.pack(fill="x", pady=(12, 0))
        registros = {r["id_actividad"]: r for r in self.controlador.datos["registros"]}
        solo_con_cupo = tk.BooleanVar(value=False)
        if self.controlador.rol == "Voluntario" and not personales:
            ttk.Checkbutton(barra, text="Solo con cupos abiertos", variable=solo_con_cupo,
                            command=lambda: cargar()).pack(side="left", padx=10)
        def cargar(*_):
            self.aviso("", error=False)
            tabla.delete(*tabla.get_children())
            for i, a in self.controlador.datos["actividades"].items():
                if zona.get() != "Todas" and a["zona"] != zona.get():
                    continue
                valores = [a["nombre"], a["zona"]]
                if personales:
                    if i not in registros:
                        continue
                    valores += [registros[i]["estado"], registros[i]["asistencia"] if registros[i]["estado"] != "Cancelada" else "—"]
                elif self.gestiona_jornadas():
                    valores += [a["cupo"], a["inscritos"], a["estado"]]
                else:
                    if a["estado"] not in ACTIVITY_STATES[:2]:
                        continue
                    if solo_con_cupo.get() and (a["estado"] != "Inscripciones abiertas" or a["inscritos"] >= a["cupo"]):
                        continue
                    valores += [str(a["fecha"])[:16], max(0, a["cupo"] - a["inscritos"]), a["estado"]]
                tabla.insert("", "end", iid=str(i), values=valores, tags=(valores[2] if personales else a["estado"],) + (("alterna",) if len(tabla.get_children()) % 2 else ()))
            tabla.configure(height=max(2, min(5, len(tabla.get_children()))))
            if tabla.get_children():
                tabla.selection_set(tabla.get_children()[0])
            else:
                self.aviso("Todavía no hay registros para esta selección.", error=False)
        def detalle():
            i = self.seleccionado(tabla)
            if i:
                a = self.controlador.datos["actividades"][i]
                self.ver_detalle(a["nombre"], f"Zona: {a['zona']}\nLugar: {a['lugar']}\nFecha: {a['fecha']}\n"
                                 f"Cupos: {a['cupo']}\nInscritos: {a['inscritos']}\nEstado: {a['estado']}")
        def editar():
            i = self.seleccionado(tabla)
            if i:
                self.editar_actividad(i)
        if self.gestiona_jornadas():
            ttk.Button(pie, text="Editar", command=editar).pack(side="left", padx=(0, 6))
            def asistencia():
                i = self.seleccionado(tabla)
                if i:
                    self.mostrar_panel("Asistencia", actividad=i)
            ttk.Button(pie, text="Registrar asistencia", command=asistencia).pack(side="left")
        elif self.controlador.rol == "Voluntario":
            etiqueta = "Cancelar inscripción" if personales else "Inscribirme"
            ttk.Button(pie, text=etiqueta, style="Primary.TButton",
                       command=lambda: self.inscripcion(tabla, personales)).pack(side="left")
            if personales:
                ttk.Button(pie, text="Ver capacitaciones", command=lambda: self.consultar_pestana("Capacitaciones")).pack(side="left", padx=6)
        else:
            solicitudes = self.controlador.datos["solicitudes"]
            puede_solicitar = not solicitudes or solicitudes[0]["estado"] == "Rechazada"
            tarjeta = ttk.Frame(pagina, style="Card.TFrame", padding=(16, 12))
            tarjeta.pack(fill="x", pady=8)
            ttk.Label(tarjeta, text="Voluntariado", style="Card.TLabel",
                      font=("Arial", 14, "bold")).pack(anchor="w")
            if solicitudes:
                ttk.Label(tarjeta, text=f"Estado de la solicitud · {solicitudes[0]['estado']}",
                          style="Card.TLabel").pack(anchor="w", pady=(3, 4))
            ttk.Button(tarjeta, text="Solicitar ser voluntario" if puede_solicitar else "Ver mi solicitud",
                       style="Primary.TButton", command=self.solicitar_ingreso if puede_solicitar
                       else lambda: self.mostrar_panel("Mi solicitud")).pack(anchor="w", pady=(6, 0))
        ttk.Button(pie, text="Ver detalle", command=detalle).pack(side="right")
        filtro.bind("<<ComboboxSelected>>", cargar)
        tabla.bind("<Double-1>", lambda e: detalle() if tabla.identify_row(e.y) else None)
        cargar()

    def inscripcion(self, tabla, cancelar):
        codigo = self.seleccionado(tabla)
        if self.controlador.rol != "Voluntario" or not codigo:
            return
        self.operar(lambda: self.modelo.cambiar_inscripcion(codigo, self.controlador.usuario, cancelar),
                    "Inscripción cancelada." if cancelar else "Inscripción registrada.")

    def ver_solicitudes(self):
        pagina = self.pagina("Solicitudes")
        ttk.Label(pagina, text="Solicitudes de voluntariado" if self.es_admin() else "Mi solicitud",
                  style="Title.TLabel").pack(anchor="w", pady=(0, 12))
        if not self.es_admin():
            solicitudes = self.controlador.datos["solicitudes"]
            estado = solicitudes[0]["estado"] if solicitudes else "Por enviar"
            ttk.Label(pagina, text=f"Estado de tu última solicitud · {estado}").pack(anchor="w", pady=(0, 8))
            if estado in ("Por enviar", "Rechazada"):
                ttk.Button(pagina, text="Solicitar ser voluntario", command=self.solicitar_ingreso,
                           style="Primary.TButton").pack(anchor="w", pady=6)
        barra = ttk.Frame(pagina)
        barra.pack(fill="x")
        filas = [(s["id_solicitud"], (s["nombre"]+" "+s["apellido_paterno"], s["motivo"], s["estado"]),s["estado"]) for s in self.controlador.datos["solicitudes"]]
        tabla = self.tabla(pagina,[("Voluntario",175),("Motivo",320),("Estado",120)],filas)
        if self.es_admin():
            def resolver(estado):
                codigo = self.seleccionado(tabla)
                if codigo:
                    self.operar(lambda: self.modelo.resolver(codigo,self.controlador.cuenta_id,estado), "Solicitud actualizada.")
            for texto,estado in (("Aprobar","Aprobada"),("Rechazar","Rechazada")):
                ttk.Button(barra,text=texto,command=lambda e=estado:resolver(e)).pack(side="right",padx=4)

    def ver_alertas(self):
        pagina = self.pagina("Alertas")
        ttk.Label(pagina, text="Zonas y alertas", style="Title.TLabel").pack(anchor="w", pady=(0, 12))
        if self.es_admin():
            barra = ttk.Frame(pagina)
            barra.pack(fill="x")
            ttk.Button(barra,text="Registrar zona",command=self.crear_zona).pack(side="left")
            ttk.Button(barra,text="Registrar alerta",command=self.crear_alerta).pack(side="left",padx=5)
        filas = [(i,(a["zona"],a["tipo"],a["referencia"],a["fecha_hora"],a["estado"]),a["estado"]) for i,a in self.controlador.datos["alertas"].items()]
        self.tabla(pagina,[("Zona",140),("Tipo",160),("Referencia",220),("Fecha y hora",160),("Estado",100)],filas)

    def crear_zona(self):
        def guardar(v):
            return self.operar(lambda:self.modelo.crear_zona(v["zona"]),"Zona registrada.")
        self.formulario("Nueva zona de San Ignacio de Velasco",[("zona","Nombre de la zona",())],{},guardar)

    def crear_alerta(self):
        zonas = tuple(f"{i} · {nombre}" for i,nombre in self.controlador.datos["zonas"].items())
        if not zonas:
            self.aviso("Registra una zona antes de crear una alerta."); return
        campos = [("zona","Zona",zonas),("tipo","Tipo de alerta",("Humo","Quema reportada","Incendio reportado")),
                  ("fuente","Fuente del aviso",()),("referencia","Referencia del aviso",()),
                  ("latitud","Latitud",()),("longitud","Longitud",()),("area_ha","Hectáreas (opcional)",()),
                  ("detalles","Detalles (opcional)",())]
        def guardar(v):
            return self.operar(lambda:self.modelo.crear_alerta(v),"Alerta registrada.")
        self.formulario("Registrar alerta ambiental",campos,{},guardar)

    def ver_resumen(self):
        pagina = self.pagina("Reportes")
        ttk.Label(pagina, text="Reportes de participación", style="Title.TLabel").pack(anchor="w", pady=(0, 12))
        barra = ttk.Frame(pagina)
        barra.pack(fill="x")
        etiquetas = ["Todas las zonas", *self.controlador.datos["zonas"].values()]
        zona = tk.StringVar(value=etiquetas[0])
        ttk.Combobox(barra,textvariable=zona,values=etiquetas,state="readonly",width=20).pack(side="left")
        ttk.Label(barra,text="Fecha (AAAA-MM-DD)").pack(side="left",padx=5)
        dia = ttk.Entry(barra,width=13)
        dia.pack(side="left")
        campos = [("Actividad",245),("Zona",130),("Fecha",160),("Cupo",60),("Inscritos",65),("Asistieron",75)]
        tabla = self.tabla(pagina,campos,[])
        def filtrar():
            valor = dia.get().strip()
            if valor:
                try:
                    if date.fromisoformat(valor).isoformat()!=valor:
                        raise ValueError
                except ValueError:
                    self.aviso("Usa una fecha AAAA-MM-DD.");return False
            tabla.delete(*tabla.get_children())
            for i,a in self.controlador.datos["actividades"].items():
                if zona.get()!=etiquetas[0] and zona.get()!=a["zona"]:
                    continue
                if valor and str(a["fecha"])[:10]!=valor:
                    continue
                vigentes = [r for r in self.controlador.datos["registros"] if r["id_actividad"]==i and r["estado"]=="Confirmada"]
                datos = (a["nombre"],a["zona"],str(a["fecha"])[:16],a["cupo"],len(vigentes),sum(r["asistencia"]=="Asistió" for r in vigentes))
                tabla.insert("","end",values=datos)
            return True
        def exportar():
            if not filtrar():
                return
            ruta = filedialog.asksaveasfilename(parent=self,defaultextension=".csv",filetypes=[("Archivo CSV","*.csv")])
            if ruta:
                try:
                    with open(ruta,"w",encoding="utf-8-sig",newline="") as archivo:
                        escritor=csv.writer(archivo)
                        escritor.writerow([nombre for nombre,_ in campos])
                        for i in tabla.get_children():
                            escritor.writerow(tabla.item(i,"values"))
                except OSError:
                    self.aviso("Revisa la carpeta de destino y vuelve a guardar.");return
                self.aviso("Reporte guardado.",error=False)
        ttk.Button(barra,text="Filtrar",command=filtrar).pack(side="left",padx=5)
        ttk.Button(barra,text="Exportar CSV",command=exportar).pack(side="right")
        filtrar()

    def ver_asistencia(self, actividad=None):
        pagina = self.pagina("Asistencia")
        ttk.Label(pagina, text="Registro de asistencia", style="Title.TLabel").pack(anchor="w", pady=(0, 12))
        if actividad is not None:
            ttk.Label(pagina, text=self.controlador.datos["actividades"][actividad]["nombre"]).pack(anchor="w")
        barra = ttk.Frame(pagina)
        barra.pack(fill="x")
        filas = [(i["id_inscripcion"],(i["actividad"],i["nombre"]+" "+i["apellido"],i["estado"],i["asistencia"]),i["estado"]) for i in self.controlador.datos["registros"]
                 if i["estado"] == "Confirmada" and (actividad is None or i["id_actividad"] == actividad)]
        tabla = self.tabla(pagina,[("Capacitación",270),("Voluntario",180),("Inscripción",120),("Asistencia",120)],filas)
        if self.gestiona_jornadas():
            def marcar(valor):
                codigo = self.seleccionado(tabla)
                if codigo:
                    self.operar(lambda:self.modelo.registrar_asistencia(codigo,valor),"Asistencia guardada.")
            for valor in ("Asistió","No asistió","Justificado"):
                ttk.Button(barra,text=valor,command=lambda v=valor:marcar(v)).pack(side="left",padx=4)

    def abrir_editor(self):
        self.limpiar()
        self.cabecera()
        self.contenido = ttk.Frame(self.base, padding=(28, 18))
        self.contenido.pack(fill="both", expand=True)

    def ver_detalle(self, titulo, contenido, al_marcar=None):
        self.pestana_origen = self.pestana_actual()
        self.abrir_editor()
        ttk.Button(self.contenido, text="Volver", command=lambda: self.volver(self.pestana_origen)).pack(anchor="w")
        ttk.Label(self.contenido, text=titulo, style="Title.TLabel").pack(anchor="w", pady=10)
        area = tk.Text(self.contenido, wrap="word", font=("Arial", 11), height=12, padx=12, pady=12)
        area.insert("1.0", contenido)
        area.configure(state="disabled")
        area.pack(fill="both", expand=True)
        self.aviso_formulario = tk.StringVar()
        ttk.Label(self.contenido, textvariable=self.aviso_formulario, foreground=RED).pack(anchor="w")
        if al_marcar is not None:
            ttk.Button(self.contenido, text="Marcar como leído", command=al_marcar).pack(anchor="e", pady=8)

    def formulario(self, titulo, campos, datos, al_guardar, texto_guardar="Guardar"):
        self.pestana_origen = self.pestana_actual()
        origen = self.pestana_origen
        self.abrir_editor()
        ttk.Label(self.contenido, text=titulo, style="Title.TLabel").pack(anchor="w", pady=(0, 6))
        pie = ttk.Frame(self.contenido)
        pie.pack(side="bottom", fill="x")
        lienzo = tk.Canvas(self.contenido, highlightthickness=0, background=ttk.Style(self).lookup("TFrame", "background"))
        barra = ttk.Scrollbar(self.contenido, orient="vertical", command=lienzo.yview)
        barra.pack(side="right", fill="y")
        lienzo.pack(fill="both", expand=True)
        lienzo.configure(yscrollcommand=barra.set)
        marco = ttk.Frame(lienzo, padding=(0, 0, 12, 0))
        panel = lienzo.create_window((0, 0), window=marco, anchor="nw")
        marco.bind("<Configure>", lambda _: lienzo.configure(scrollregion=lienzo.bbox("all")))
        lienzo.bind("<Configure>", lambda evento: lienzo.itemconfigure(panel, width=evento.width))

        variables, controles = {}, {}
        rejilla = ttk.Frame(marco)
        rejilla.pack(fill="x")
        for columna in (0, 1):
            rejilla.columnconfigure(columna, weight=1, uniform="campos")
        for indice, (clave, etiqueta, opciones) in enumerate(campos):
            fila, columna = divmod(indice, 2)
            celda = ttk.Frame(rejilla, padding=(0, 3, 16, 3))
            celda.grid(row=fila, column=columna, sticky="new")
            ttk.Label(celda, text=etiqueta).pack(anchor="w", pady=(0, 2))
            valor = datos.get(clave)
            variable = tk.StringVar(value=str(valor if valor is not None else opciones[0] if opciones else ""))
            variables[clave] = variable
            if opciones:
                control = ttk.Combobox(celda, textvariable=variable, values=opciones, state="readonly")
            else:
                control = ttk.Entry(celda, textvariable=variable, show="•" if clave in ("clave", "confirmar_clave") else "")
            controles[clave] = control
            control.pack(fill="x")
            error = tk.StringVar()
            self.errores_formulario[clave] = error
            etiqueta_error = ttk.Label(celda, textvariable=error, foreground=RED, wraplength=350)

            def desplegar(*_, label=etiqueta_error, aviso=error):
                if aviso.get():
                    label.pack(anchor="w", pady=(2, 0))
                else:
                    label.pack_forget()

            error.trace_add("write", desplegar)
            variable.trace_add("write", lambda *_, aviso=error: aviso.set(""))

        self.aviso_formulario = tk.StringVar()
        ttk.Label(pie, textvariable=self.aviso_formulario, foreground=RED, wraplength=650).pack(anchor="w")

        def confirmar():
            valores = {
                clave: variable.get() if clave in ("clave", "confirmar_clave") else variable.get().strip()
                for clave, variable in variables.items()
            }
            errores = self.controlador.validar(valores)
            for clave, aviso in self.errores_formulario.items():
                aviso.set(errores.get(clave, ""))
            self.aviso("")
            if errores:
                self.update_idletasks()
                control = controles[next(iter(errores))]
                control.focus_set()
                superior = control.winfo_rooty() - lienzo.winfo_rooty()
                if not 0 <= superior <= lienzo.winfo_height() - 65:
                    lienzo.yview_moveto((control.winfo_rooty() - marco.winfo_rooty()) / max(marco.winfo_height(), 1))
                return
            al_guardar(valores)

        ttk.Button(pie, text=texto_guardar, style="Primary.TButton", command=confirmar).pack(side="right", padx=(8, 0))
        ttk.Button(pie, text="Cancelar", command=lambda: self.volver(origen)).pack(side="right")
        next(iter(controles.values())).focus_set()

    def editar_perfil(self):
        campos = [("nombre", "Nombre", ()), ("correo", "Correo electrónico", ()),
                  ]
        if not self.gestiona_jornadas():
            campos += [("apellido_paterno", "Apellido paterno", ()),
                       ("apellido_materno", "Apellido materno (opcional)", ())]
            if self.controlador.usuario is not None:
                campos.append(("disponibilidad", "Disponibilidad", ()))
        anterior = self.obtener_perfil()

        def guardar(valores):
            if self.gestiona_jornadas():
                return self.operar(lambda: self.modelo.guardar_perfil_admin(self.controlador.cuenta_id, valores, anterior), "Perfil actualizado.")
            if self.controlador.usuario is None:
                return self.operar(lambda: self.modelo.ejecutar(
                    "UPDATE usuario SET nombre=%s,correo=%s,apellido_paterno=%s,apellido_materno=%s WHERE id_usuario=%s AND rol='Usuario'",
                    (valores["nombre"], valores["correo"], valores["apellido_paterno"], valores["apellido_materno"] or None,
                     self.controlador.cuenta_id)), "Perfil actualizado.")
            return self.operar(lambda: self.modelo.guardar_voluntario_sql(self.controlador.usuario, valores, anterior, perfil=True),
                               "Perfil actualizado.")

        self.formulario("Mi perfil", campos, anterior, guardar)

    def editar_voluntario(self, codigo=None):
        if not self.es_admin():
            return
        anterior = self.controlador.datos["voluntarios"].get(codigo)
        campos = DATOS_VOLUNTARIO + [("estado", "Estado", VOLUNTEER_STATES)]

        def guardar(valores):
            return self.operar(lambda: self.modelo.guardar_voluntario_sql(codigo, valores, anterior),
                               "Voluntario guardado.")

        self.formulario("Voluntario", campos, anterior or {"estado": "Pendiente"}, guardar)

    def editar_actividad(self, codigo=None):
        if not self.gestiona_jornadas():
            return
        anterior = self.controlador.datos["actividades"].get(codigo)
        zonas = {i:f"{i} · {z}" for i,z in self.controlador.datos["zonas"].items()}
        alertas = {i:f"{i} · {a['zona']} · {a['referencia']}" for i,a in self.controlador.datos["alertas"].items()}
        campos = [("nombre","Actividad",()), ("zona","Zona",tuple(zonas.values())),
                  ("alerta","Alerta relacionada",("Ninguna",*alertas.values())),
                  ("fecha","Fecha y hora (segundos opcionales)",()),("lugar","Lugar",()),
                  ("cupo","Cupo",()),("estado","Estado",ACTIVITY_STATES),
                  ("latitud","Latitud del encuentro (opcional)",()),("longitud","Longitud del encuentro (opcional)",())]
        def guardar(valores):
            return self.operar(lambda:self.modelo.guardar_actividad_sql(codigo,valores,anterior),"Actividad guardada.")
        if not zonas:
            self.aviso("Registra una zona antes de programar una capacitación."); return
        datos = {"cupo":25}
        if anterior:
            datos = dict(anterior,fecha=str(anterior["fecha"]),zona=zonas.get(anterior["id_zona"],""),
                         alerta=alertas.get(anterior["id_alerta"],"Ninguna"))
        self.formulario("Editar capacitación" if anterior else "Nueva capacitación",campos,datos,guardar)

if __name__ == "__main__":
    Voltria().mainloop()
