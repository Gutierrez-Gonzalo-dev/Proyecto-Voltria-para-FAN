import csv

try:
    from PIL import Image, ImageTk, ImageOps
except ImportError:
    Image = ImageTk = ImageOps = None
import webbrowser
from urllib.parse import urlencode

try:
    from tkintermapview import TkinterMapView
except ImportError:
    TkinterMapView = None

try:
    from tkcalendar import DateEntry
except ImportError:
    DateEntry = None

import hashlib
import hmac
import os
import re
import base64
import tkinter as tk
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path


CARPETA_PROYECTO = Path(__file__).resolve().parent
FONDO_LOGIN = CARPETA_PROYECTO / "voltria_login_bg.jpg"
LOGO_VOLTRIA = CARPETA_PROYECTO / "voltria_logo.png"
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
COORDINADOR_ACCENT = "#26ffa8"

MESES = ("Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic")

HECTAREAS = {
    "Bolivia": dict(enumerate((
        24283, 1868836, 4693297, 2616654, 5817673, 5601132, 4162889, 3818018,
        2816848, 1921975, 8389907, 2802567, 2571535, 1585599, 2973466, 3799692,
        5013132, 3604823, 1826015, 5297122, 4990136, 4199929, 4467158, 6382464,
        12658157, 2090103), 2000)),
    "Santa Cruz": dict(enumerate((
        1477030, 870160, 819280, 4202100, 2073390, 2860100, 1112560, 815040,
        8737850, 347259), 2016)),
    "San Ignacio de Velasco": dict(enumerate((
        820600, 658600, 462600, 487500, 166800, 1554400), 2019)),
}
MESES_BOLIVIA = dict(zip(MESES[:9], (
    117000, 61000, 57000, 50000, 157000, 451000, 1101000, 3454000, 4677000)))
FUENTES_SERIE = {
    "Bolivia": "DGF–SIMB · Plan de prevención de incendios forestales 2026, tabla 1. Incluye quemas e incendios.",
    "Santa Cruz": "ICE · Incendios forestales en Santa Cruz, p. 1 y boletín de la gestión 2025.",
    "San Ignacio de Velasco": "ICE · Incendios forestales en Santa Cruz, p. 4. Serie municipal anual 2019–2024.",
}
CORTES = {
    "Bolivia": "2 dic 2026   ·   ≈ 2 millones de ha acumuladas. Estimación provisional de GWIS publicada por WorldFires.",
    "Santa Cruz": "23 nov 2026   ·   SATIF reportó 57.403 ha afectadas en el departamento (El Día).",
    "San Ignacio de Velasco": "20 oct 2025   ·   113.862 ha acumuladas en el municipio.   23 nov 2026   ·   4.283 ha en un incendio puntual. SATIF, vía La Razón y El Día.",
}


def grafica_ambiental(canvas, serie, indice, mini=False):
    import math
    canvas.delete("all")
    ancho, alto = canvas.winfo_width(), canvas.winfo_height()
    if ancho < 70 or alto < 30:
        return []
    valores = list(serie.values())
    etiquetas = list(serie)
    izquierda, derecha, arriba, abajo = (6, ancho-7, 6, alto-6) if mini else (98, ancho-34, 22, alto-39)
    if derecha < izquierda or abajo <= arriba:
        return []
    escala = 10 ** math.floor(math.log10(max(valores)/4))
    paso = next(x*escala for x in (1, 2, 2.5, 5, 10) if x*escala >= max(valores)/4)
    divisiones = math.ceil(max(valores)/paso)
    techo = paso * divisiones
    if not mini:
        for n in range(divisiones+1):
            y = abajo - n*(abajo-arriba)/divisiones
            canvas.create_line(izquierda, y, derecha, y, fill="#e2ebe6", width=1)
            canvas.create_text(izquierda-12, y, text=cifra(paso*n), fill="#536f65",
                               anchor="e", font=("Arial", 9))
    dx = (derecha-izquierda)/max(1, len(valores)-1)
    puntos = [(izquierda+i*dx if len(valores)>1 else (izquierda+derecha)/2,
               abajo-(abajo-arriba)*valor/techo) for i,valor in enumerate(valores)]
    if len(puntos)>1:
        coords = [v for par in puntos for v in par]
        canvas.create_polygon(puntos[0][0], abajo, *coords, puntos[-1][0], abajo,
                              fill="#e6f5eb", outline="")
        canvas.create_line(*coords, fill="#2a8961", width=2 if mini else 2.5)
    if not mini:
        x, y = puntos[indice]
        canvas.create_line(x, arriba, x, abajo, fill="#68ab8a", dash=(3,4))
        canvas.create_oval(x-10,y-10,x+10,y+10,fill="#bcf0d2",outline="")
    salto = max(1, math.ceil(46/max(1,dx)))
    for i, (x,y) in enumerate(puntos):
        radio = (3 if i==indice else 1.6) if mini else (6 if i==indice else 4.5)
        canvas.create_oval(x-radio,y-radio,x+radio,y+radio,fill="#125941" if i==indice else "#228159",
                           outline="white",width=1 if mini else 1.5)
        if not mini and (i==len(puntos)-1 or (i%salto==0 and derecha-x>=42)):
            canvas.create_text(x, abajo+18, text=etiquetas[i], fill="#425f55",font=("Arial",9))
    return puntos


def cifra(valor):
    texto = f"{valor:,.2f}".rstrip("0").rstrip(".")
    return texto.translate(str.maketrans(",.", ".,"))


BOLIVIA = [(-62.846, -22.035), (-63.987, -21.994), (-64.377, -22.798), (-64.965, -22.076), (-66.273, -21.832), (-67.107, -22.736), (-67.828, -22.873), (-68.22, -21.494), (-68.757, -20.373), (-68.442, -19.405), (-68.967, -18.982), (-69.1, -18.26), (-69.59, -17.58), (-68.96, -16.501), (-69.39, -15.66), (-69.16, -15.324), (-69.34, -14.953), (-68.949, -14.454), (-68.929, -13.603), (-68.88, -12.9), (-68.665, -12.561), (-69.53, -10.952), (-68.786, -11.036), (-68.271, -11.015), (-68.048, -10.712), (-67.174, -10.307), (-66.647, -9.931), (-65.338, -9.762), (-65.445, -10.511), (-65.322, -10.896), (-65.402, -11.566), (-64.316, -12.462), (-63.196, -12.627), (-62.803, -13.001), (-62.127, -13.199), (-61.713, -13.489), (-61.084, -13.479), (-60.503, -13.776), (-60.459, -14.354), (-60.264, -14.646), (-60.251, -15.077), (-60.543, -15.094), (-60.158, -16.258), (-58.241, -16.3), (-58.388, -16.877), (-58.281, -17.272), (-57.735, -17.552), (-57.498, -18.174), (-57.676, -18.962), (-57.95, -19.4), (-57.854, -19.97), (-58.166, -20.177), (-58.183, -19.868), (-59.115, -19.357), (-60.044, -19.343), (-61.786, -19.634), (-62.266, -20.514), (-62.291, -21.052), (-62.685, -22.249), (-62.846, -22.035)]

def matriz_geografica(puntos, filas=6, columnas=10, limites=None):
    puntos = [p for p in puntos if p.get("latitud") is not None and p.get("longitud") is not None]
    matriz = [[[] for _ in range(columnas)] for _ in range(filas)]
    if not puntos:
        return matriz, limites
    latitudes = [float(p["latitud"]) for p in puntos]
    longitudes = [float(p["longitud"]) for p in puntos]

    def extremos(valores, limite):
        margen = max((max(valores)-min(valores))*0.05, 0.0005)
        return max(-limite,min(valores)-margen), min(limite,max(valores)+margen)

    if limites is None:
        limites = (*extremos(latitudes,90), *extremos(longitudes,180))
    sur,norte,oeste,este = limites
    for p,lat,lon in zip(puntos,latitudes,longitudes):
        f=min(filas-1,int((norte-lat)/(norte-sur)*filas))
        c=min(columnas-1,int((lon-oeste)/(este-oeste)*columnas))
        matriz[f][c].append(p)
    return matriz,(sur,norte,oeste,este)


def dibujar_mapa(c):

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


def dibujar_fondo_botanico(c):

    import math
    c.delete("decoracion")
    w,h=c.winfo_width(),c.winfo_height()
    if min(w,h)<20: return
    def mezcla(a,b,f):
        return "#%02x%02x%02x" % tuple(round(x+(y-x)*f) for x,y in zip(a,b))
    for i in range(48):
        c.create_rectangle(0,h*i/48,w,h*(i+1)/48+1,fill=mezcla((11,46,38),(30,91,65),i/47),outline="",tags="decoracion")
    def hoja(x,y,angulo,largo,ancho,color):
        a=math.radians(angulo); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx
        def pt(t,v): return (x+dx*t+nx*v,y+dy*t+ny*v)
        puntos=[pt(0,0),pt(largo*.35,ancho),pt(largo*.72,ancho*.55),pt(largo,0),pt(largo*.72,-ancho*.55),pt(largo*.35,-ancho)]
        c.create_polygon(*[v for punto in puntos for v in punto],fill=color,outline="",smooth=True,splinesteps=24,tags="decoracion")
        c.create_line(*pt(0,0),*pt(largo*.84,0),fill="#779d79",width=1,tags="decoracion")
    def rama(x,y,angulo,largo):
        a=math.radians(angulo); dx,dy=math.cos(a),math.sin(a)
        c.create_line(x,y,x+dx*largo,y+dy*largo,fill="#729775",width=2,tags="decoracion")
        for j in range(1,7):
            t=j/7; px=x+dx*largo*t; py=y+dy*largo*t
            for lado in (-1,1):
                hoja(px,py,angulo+lado*(47+8*(j%2)),largo*(.29-.018*j),largo*.055,["#286448","#387b55","#4b8962","#598d65"][ (j+(lado==1))%4])
    rama(-18,h*.83,-42,min(w,h)*.64)
    rama(w*.43,h+30,-115,min(w,h)*.65)
    rama(w+12,h*.23,162,min(w,h)*.50)
    rama(w*.67,-15,65,min(w,h)*.40)
    rama(w*.03,-18,66,min(w,h)*.37)
    c.tag_lower("decoracion")


def dibujar_serie(c, etiquetas, series):

    import math
    c.delete("all")
    w,h=c.winfo_width(),c.winfo_height()
    if w<140 or h<100 or not etiquetas or not series: return
    l,r,t,b=53,w-24,34,h-42
    if b<=t+10: return
    maximo=max(1,max(max(s[2],default=0) for s in series))
    base=10**math.floor(math.log10(max(1,maximo/4)))
    paso=max(1,int(next(n*base for n in (1,2,5,10) if n*base>=maximo/4)))
    techo=max(paso,math.ceil(maximo/paso)*paso)
    c.create_rectangle(l,t,r,b,fill="#f9fcfa",outline="")
    for n in range(0,techo+1,paso):
        y=b-(b-t)*n/techo
        c.create_line(l,y,r,y,fill="#dfe9e3",dash=(3,4) if n else ())
        c.create_text(l-8,y,text=f"{n:,}".replace(",","."),anchor="e",fill="#536b60",font=("Arial",8))
    c.create_line(l,t,l,b,r,b,fill="#819d90",width=1)
    dx=(r-l)/max(1,len(etiquetas)-1)
    for i,mes in enumerate(etiquetas):
        x=l+i*dx if len(etiquetas)>1 else (l+r)/2
        if i % max(1,math.ceil(34/max(dx,1)))==0 or i==len(etiquetas)-1:
            c.create_text(x,b+13,text=mes,fill="#536b60",font=("Arial",8))
    for j,(nombre,color,vals) in enumerate(series):
        xs=12+j*(w-24)/max(1,len(series))
        c.create_line(xs,12,xs+20,12,fill=color,width=2,dash=() if j==0 else (4,3))
        c.create_oval(xs+7,8,xs+15,16,fill=color,outline="white")
        c.create_text(xs+26,12,text=nombre,anchor="w",fill=color,font=("Arial",9,"bold"))
    puntos=[]
    for j,(nombre,color,vals) in enumerate(series):
        pts=[(l+i*dx if len(etiquetas)>1 else (l+r)/2,b-(b-t)*v/techo) for i,v in enumerate(vals)]
        if len(pts)>1:
            c.create_line(*[p for point in pts for p in point],fill=color,width=2.5,dash=() if j==0 else (5,3))
        for i,(x,y) in enumerate(pts):
            if j==0:
                c.create_oval(x-4.5,y-4.5,x+4.5,y+4.5,fill=color,outline="white",width=1.5)
            else:
                c.create_rectangle(x-3.5,y-3.5,x+3.5,y+3.5,fill="white",outline=color,width=2)
            puntos.append((x,y,i,j,vals[i]))
            if dx>=45 and (vals[i]!=0 or len(series)==1):
                c.create_text(x,y-12 if j==0 else min(b+1,y+12),text=cifra(vals[i]),fill=color,font=("Arial",8,"bold"))
    pie=c.create_text(w/2,h-9,text="Periodo (x) · Valor observado f(x) · Pasa el cursor por los puntos",fill="#536b60",font=("Arial",8))
    def mover(evento):
        if not puntos:return
        x,y,i,j,v=min(puntos,key=lambda q:(q[0]-evento.x)**2+(q[1]-evento.y)**2)
        c.delete("cursor_grafica")
        if (x-evento.x)**2+(y-evento.y)**2<=22**2:
            c.create_line(x,t,x,b,fill="#9fb7a9",dash=(2,3),tags="cursor_grafica")
            c.create_oval(x-7,y-7,x+7,y+7,outline=series[j][1],width=2,tags="cursor_grafica")
            texto=etiquetas[i]+"  |  "+"  ·  ".join(f"{nombre}: {cifra(vals[i])}" for nombre,_,vals in series)
            c.itemconfigure(pie,text=texto)
        else:
            c.itemconfigure(pie,text="Periodo (x) · Valor observado f(x) · Pasa el cursor por los puntos")
    def salir(evento):
        c.delete("cursor_grafica")
        c.itemconfigure(pie,text="Periodo (x) · Valor observado f(x) · Pasa el cursor por los puntos")
    c.bind("<Motion>",mover)
    c.bind("<Leave>",salir)


def periodos_participacion(actividades, anio, modo):

    fechas=sorted({str(a["fecha"])[:10] for a in actividades if str(a["fecha"])[:4]==anio})
    if modo=="Por día" and fechas:
        inicio,fin=date.fromisoformat(fechas[0]),date.fromisoformat(fechas[-1])
        fechas=[(inicio+timedelta(days=i)).isoformat() for i in range((fin-inicio).days+1)]
        etiquetas=[f"{f[8:10]}/{f[5:7]}" for f in fechas]
        return etiquetas, {f:i for i,f in enumerate(fechas)}, lambda f:f[:10]
    return MESES, {f"{i+1:02d}":i for i in range(12)}, lambda f:f[5:7]


def filas_reporte_participacion(datos, zona="", estado="", desde="", hasta=""):
    for fecha in (desde, hasta):
        if fecha:
            try:
                if date.fromisoformat(fecha).isoformat() != fecha:
                    raise ValueError
            except ValueError:
                raise ValueError("Escribe las fechas con el formato AAAA-MM-DD.") from None
    if desde and hasta and desde > hasta:
        raise ValueError("La fecha inicial debe ser igual o anterior a la fecha final.")

    confirmadas = {}
    asistentes = {}
    for registro in datos["registros"]:
        if registro["estado"] == "Confirmada":
            codigo = registro["id_actividad"]
            confirmadas[codigo] = confirmadas.get(codigo, 0) + 1
            if registro["asistencia"] == "Asistió":
                asistentes[codigo] = asistentes.get(codigo, 0) + 1

    filas = []
    for codigo, actividad in datos["actividades"].items():
        fecha = str(actividad["fecha"])
        dia = fecha[:10]
        if (zona and actividad["zona"] != zona) or (estado and actividad["estado"] != estado):
            continue
        if (desde and dia < desde) or (hasta and dia > hasta):
            continue
        inscritos = confirmadas.get(codigo, 0)
        asistieron = asistentes.get(codigo, 0)
        porcentaje = f"{100 * asistieron / inscritos:.1f}".replace(".", ",") + " %" if inscritos else "Sin inscritos"
        filas.append((actividad["nombre"], actividad["zona"], fecha[:16], actividad["estado"],
                      actividad["cupo"], inscritos, asistieron, porcentaje))
    return filas


def puerto_xampp(archivo):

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
DOMINIO_VOLTRIA = "@voltria.eco.bo"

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
                                 z.nombre AS zona, a.estado, COALESCE(a.latitud,s.latitud) AS latitud,
                                 COALESCE(a.longitud,s.longitud) AS longitud, s.nombre AS referencia
                          FROM actividad a JOIN zona z ON z.id_zona=a.id_zona
                          JOIN sala s ON s.id_sala=a.id_sala"""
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
                cursor.execute("""SELECT s.id_sala AS codigo, 'Sala' AS capa, s.nombre AS titulo,
                                         z.nombre AS zona, 'Activo' AS estado, s.latitud, s.longitud,
                                         CONCAT(s.capacidad,' plazas',IF(s.direccion IS NULL,'',CONCAT(' · ',s.direccion))) AS referencia
                                  FROM sala s JOIN zona z ON z.id_zona=s.id_zona WHERE s.activo=1 AND z.activo=1""")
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
            cursor.execute("SELECT id_usuario,password_hash FROM usuario WHERE (correo=%s OR correo_alterno=%s) AND activo=1 FOR UPDATE", (correo,correo))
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
            salas = {}
            if gestion:
                cursor.execute("""SELECT s.*, z.nombre AS zona FROM sala s JOIN zona z ON z.id_zona=s.id_zona ORDER BY z.nombre,s.nombre""")
                salas = {r["id_sala"]:r for r in cursor.fetchall()}
            cursor.execute("""SELECT a.id_actividad,a.id_zona,a.id_alerta,a.id_sala,a.nombre,a.fecha_actividad,s.nombre AS lugar,a.cupo,a.estado,
                                 a.fecha_actividad AS fecha, z.nombre AS zona, z.municipio,
                                 (SELECT COUNT(*) FROM inscripcion i WHERE i.id_actividad=a.id_actividad
                                  AND i.estado <> 'Cancelada') AS inscritos
                              FROM actividad a JOIN zona z ON z.id_zona=a.id_zona JOIN sala s ON s.id_sala=a.id_sala ORDER BY fecha_actividad""")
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
                    actividades=actividades, zonas=zonas, salas=salas, alertas=alertas, solicitudes=solicitudes, registros=registros,
                    inscripciones={x["id_actividad"] for x in registros if x["estado"]!="Cancelada"})

    def guardar_voluntario_sql(self, codigo, valores, anterior, perfil=False, password_hash=None):
        identidad = (valores["nombre"], valores["apellido_paterno"], valores["apellido_materno"] or None, valores["correo"])
        with self.cursor_mysql() as cursor:
            if codigo is None:
                correo = self.validar_correo_acceso(cursor, valores["correo"], institucional=True)
                if re.fullmatch(r"voluntario\.\d+@voltria\.eco\.bo", correo):
                    raise ValueError("Ese formato se reserva para altas automáticas.")
                identidad = (*identidad[:3], correo)
                cursor.execute("""INSERT INTO usuario (nombre,apellido_paterno,apellido_materno,correo,genero,password_hash,rol)
                                  VALUES (%s,%s,%s,%s,%s,%s,'Voluntario')""", (*identidad,valores["genero"],password_hash))
                usuario_id = cursor.lastrowid
            else:
                cursor.execute("SELECT v.id_usuario,u.rol,u.correo FROM voluntario v JOIN usuario u ON u.id_usuario=v.id_usuario WHERE v.id_voluntario=%s FOR UPDATE",(codigo,))
                registro = cursor.fetchone()
                if registro is None:
                    raise ValueError("El voluntario ya no está disponible.")
                usuario_id = registro["id_usuario"]
                correo = registro["correo"] if registro["rol"] != "Usuario" else self.validar_correo_acceso(cursor, valores["correo"], cuenta_id=usuario_id)
                cursor.execute("UPDATE usuario SET nombre=%s, apellido_paterno=%s, apellido_materno=%s, correo=%s WHERE id_usuario=%s",
                               (*identidad[:3], correo, usuario_id))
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

    def validar_correo_acceso(self, cursor, correo, institucional=False, cuenta_id=0):
        correo = correo.strip().lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+",correo):
            raise ValueError("Escribe un correo válido.")
        dominio = DOMINIO_VOLTRIA if institucional else "@gmail.com"
        if not correo.endswith(dominio):
            raise ValueError("Usa un correo @voltria.eco.bo para cuentas internas." if institucional else "Las cuentas de usuario deben utilizar un correo @gmail.com.")
        cursor.execute("SELECT id_usuario FROM usuario WHERE (correo=%s OR correo_alterno=%s) AND id_usuario<>%s LIMIT 1",
                       (correo, correo, cuenta_id))
        if cursor.fetchone():
            raise ValueError("El correo ya pertenece a una cuenta.")
        return correo

    def registrar_usuario(self, valores):
        clave = valores["clave"]
        if not 8 <= len(clave) <= 128 or clave != valores["confirmar_clave"]:
            raise ValueError("Revisa la contraseña y su confirmación.")
        with self.cursor_mysql() as cursor:
            correo = self.validar_correo_acceso(cursor, valores["correo"])
            cursor.execute("SET @alta_publica=1")
            cursor.execute("""INSERT INTO usuario
            (nombre, apellido_paterno, apellido_materno, genero, correo, password_hash, rol)
            VALUES (%s,%s,%s,%s,%s,%s,'Usuario')""",
            (valores["nombre"], valores["apellido_paterno"], valores["apellido_materno"] or None,
             valores["genero"], correo, self.codificar_clave(clave)))

    def registrar_coordinador(self, valores):
        if not 8 <= len(valores["clave"]) <= 128 or valores["clave"] != valores["confirmar_clave"]:
            raise ValueError("Revisa la contraseña y su confirmación.")
        with self.cursor_mysql() as cursor:
            cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1 FOR UPDATE",(self.actor_id,))
            actor = cursor.fetchone()
            if not actor or actor["rol"] not in ("Admin","Superadmin"):
                raise ValueError("Solo administración puede crear una cuenta de coordinación.")
            correo = self.validar_correo_acceso(cursor, valores["correo"], institucional=True)
            if re.fullmatch(r"voluntario\.\d+@voltria\.eco\.bo", correo):
                raise ValueError("Ese formato se reserva para altas de voluntariado.")
            cursor.execute("""INSERT INTO usuario (nombre,apellido_paterno,apellido_materno,genero,correo,password_hash,rol)
                              VALUES (%s,%s,%s,%s,%s,%s,'Coordinador')""",
                           (valores["nombre"],valores["apellido_paterno"],valores["apellido_materno"] or None,
                            valores["genero"],correo,self.codificar_clave(valores["clave"])))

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
        self.ejecutar("UPDATE usuario SET nombre=%s WHERE id_usuario=%s AND rol IN ('Admin','Superadmin','Coordinador')",
                      (valores["nombre"],cuenta_id))

    def guardar_perfil_usuario(self, cuenta_id, valores):
        with self.cursor_mysql() as cursor:
            correo = self.validar_correo_acceso(cursor, valores["correo"], cuenta_id=cuenta_id)
            cursor.execute("UPDATE usuario SET nombre=%s,correo=%s,apellido_paterno=%s,apellido_materno=%s WHERE id_usuario=%s AND rol='Usuario'",
                           (valores["nombre"],correo,valores["apellido_paterno"],valores["apellido_materno"] or None,cuenta_id))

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
                cursor.execute("""SELECT u.id_usuario,u.correo FROM usuario u JOIN voluntario v ON v.id_usuario=u.id_usuario
                                  WHERE v.id_voluntario=%s AND u.rol='Usuario' FOR UPDATE""",(s["id_voluntario"],))
                alta=cursor.fetchone()
                if alta:
                    institucional=f"voluntario.{alta['id_usuario']}{DOMINIO_VOLTRIA}"
                    cursor.execute("""UPDATE usuario SET correo_alterno=%s,correo=%s,rol='Voluntario'
                                      WHERE id_usuario=%s AND rol='Usuario'""",
                                   (alta["correo"],institucional,alta["id_usuario"]))

    def verificar_admin(self, cursor):
        cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1 FOR UPDATE", (self.actor_id,))
        cuenta = cursor.fetchone()
        if not cuenta or cuenta["rol"] not in ("Admin", "Superadmin"):
            raise ValueError("Se requiere un perfil de administración.")

    def verificar_gestion(self, cursor):
        cursor.execute("SELECT rol FROM usuario WHERE id_usuario=%s AND activo=1 FOR UPDATE", (self.actor_id,))
        cuenta = cursor.fetchone()
        if not cuenta or cuenta["rol"] not in ("Admin", "Superadmin", "Coordinador"):
            raise ValueError("Se requiere un perfil de administración o coordinación.")

    def guardar_actividad_sql(self, codigo, valores, anterior):
        sala_id = int(valores["sala"].split(" · ")[0])
        alerta = None if valores["alerta"]=="Ninguna" else int(valores["alerta"].split(" · ")[0])
        cupo = int(valores["cupo"])
        fecha = leer_fecha_actividad(valores["fecha"])
        lat = valores.get("latitud",(anterior or {}).get("latitud"))
        lon = valores.get("longitud",(anterior or {}).get("longitud"))
        lat = None if lat in ("",None) else lat
        lon = None if lon in ("",None) else lon
        with self.cursor_mysql() as cursor:
            self.verificar_gestion(cursor)
            cursor.execute("SELECT s.*, z.activo AS zona_activa FROM sala s JOIN zona z ON z.id_zona=s.id_zona WHERE s.id_sala=%s FOR UPDATE",(sala_id,))
            sala=cursor.fetchone()
            if not sala or ((not sala["activo"] or not sala["zona_activa"]) and not (anterior and anterior.get("id_sala")==sala_id and valores["estado"] in ("Finalizada","Cancelada"))):
                raise ValueError("Selecciona una sala habilitada en una zona activa.")
            zona=sala["id_zona"]
            if not 1 <= cupo <= sala["capacidad"]:
                raise ValueError(f"El cupo debe estar entre 1 y {sala['capacidad']} plazas para esta sala.")
            if valores["estado"] != "Cancelada":
                cursor.execute("""SELECT id_actividad FROM actividad WHERE id_sala=%s AND fecha_actividad=%s
                                  AND estado<>'Cancelada' AND id_actividad<>%s LIMIT 1""",(sala_id,fecha,codigo or 0))
                if cursor.fetchone():
                    raise ValueError("La sala ya tiene una capacitación a esa fecha y hora de inicio.")
            datos = (zona,alerta,valores["nombre"],fecha,sala_id,cupo,valores["estado"],lat,lon)
            if alerta:
                cursor.execute("SELECT id_zona FROM alerta WHERE id_alerta=%s",(alerta,))
                registro = cursor.fetchone()
                if not registro or registro["id_zona"]!=zona:
                    raise ValueError("Elige una alerta de la zona seleccionada.")
            if codigo is None:
                cursor.execute("INSERT INTO actividad (id_zona,id_alerta,nombre,fecha_actividad,id_sala,cupo,estado,latitud,longitud) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",datos)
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
                cursor.execute("UPDATE actividad SET id_zona=%s,id_alerta=%s,nombre=%s,fecha_actividad=%s,id_sala=%s,cupo=%s,estado=%s,latitud=%s,longitud=%s WHERE id_actividad=%s",(*datos,codigo))

    def guardar_sala(self,codigo,v):
        capacidad=int(v["cupo"])
        if not 1 <= capacidad <= 2147483647 or not 1 <= len(v["nombre"]) <= 100:
            raise ValueError("Revisa nombre y capacidad de la sala.")
        lat,lon=v.get("latitud") or None,v.get("longitud") or None
        activo=int(v["estado"]=="Activo")
        with self.cursor_mysql() as cursor:
            self.verificar_gestion(cursor)
            if codigo is None:
                zona=int(v["zona"].split(" · ")[0])
                cursor.execute("SELECT id_zona FROM zona WHERE id_zona=%s AND activo=1",(zona,))
                if not cursor.fetchone(): raise ValueError("La zona no está habilitada.")
                cursor.execute("INSERT INTO sala (id_zona,nombre,capacidad,direccion,latitud,longitud,activo) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (zona,v["nombre"],capacidad,v.get("direccion") or None,lat,lon,activo))
            else:
                cursor.execute("SELECT id_sala FROM sala WHERE id_sala=%s FOR UPDATE",(codigo,))
                if not cursor.fetchone(): raise ValueError("La sala ya no existe.")
                cursor.execute("SELECT COALESCE(MAX(cupo),0) AS cupo FROM actividad WHERE id_sala=%s AND estado IN ('Próximamente','Inscripciones abiertas','En curso')",(codigo,))
                maximo=cursor.fetchone()["cupo"]
                if capacidad<maximo: raise ValueError(f"Hay capacitaciones vigentes con cupo de {maximo} plazas.")
                if not activo and maximo: raise ValueError("No puedes desactivar una sala con capacitaciones vigentes.")
                cursor.execute("UPDATE sala SET nombre=%s,capacidad=%s,direccion=%s,latitud=%s,longitud=%s,activo=%s WHERE id_sala=%s",
                    (v["nombre"],capacidad,v.get("direccion") or None,lat,lon,activo,codigo))

    def crear_zona(self,nombre):
        with self.cursor_mysql() as cursor:
            self.verificar_admin(cursor)
            cursor.execute("INSERT INTO zona (nombre,departamento,municipio) VALUES (%s,'SC','San Ignacio de Velasco')",(nombre,))

    def crear_alerta(self,v):
        zona=int(v["zona"].split(" · ")[0])
        with self.cursor_mysql() as cursor:
            self.verificar_admin(cursor)
            cursor.execute("""INSERT INTO alerta (id_zona,tipo,fuente,referencia,latitud,longitud,area_ha,detalles)
                             VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
                           (zona,v["tipo"],v["fuente"],v["referencia"],v["latitud"],v["longitud"],v["area_ha"] or None,v["detalles"] or None))

    def registrar_asistencia(self, inscripcion, valor):
        if valor not in ("Asistió","No asistió","Justificado"):
            raise ValueError("Selecciona un estado de asistencia.")
        with self.cursor_mysql() as cursor:
            self.verificar_gestion(cursor)
            cursor.execute("SELECT i.estado,a.estado AS etapa,(a.fecha_actividad <= NOW()) AS iniciada FROM inscripcion i JOIN actividad a USING(id_actividad) WHERE i.id_inscripcion=%s FOR UPDATE",(inscripcion,))
            registro = cursor.fetchone()
            if not registro or registro["estado"]!="Confirmada":
                raise ValueError("Selecciona una inscripción confirmada.")
            if registro["etapa"] not in ("En curso","Finalizada") or not registro["iniciada"]:
                raise ValueError("La asistencia se registra durante o después de una capacitación realizada.")
            cursor.execute("UPDATE inscripcion SET asistencia=%s WHERE id_inscripcion=%s",(valor,inscripcion))

    def participantes_habilitados(self):
        with self.cursor_mysql() as cursor:
            self.verificar_gestion(cursor)
            cursor.execute("""SELECT v.id_voluntario, CONCAT_WS(' ',u.nombre,u.apellido_paterno,u.apellido_materno) AS nombre
                              FROM voluntario v JOIN usuario u ON u.id_usuario=v.id_usuario
                              WHERE v.activo=1 AND u.activo=1 AND u.rol='Voluntario'
                              ORDER BY nombre""")
            return cursor.fetchall()

    def cambiar_inscripcion(self, actividad_id, voluntario_id, cancelar, gestion=False):
        with self.cursor_mysql() as cursor:
            if gestion:
                self.verificar_gestion(cursor)
                cursor.execute("""SELECT v.id_voluntario FROM voluntario v JOIN usuario u ON u.id_usuario=v.id_usuario
                                  WHERE v.id_voluntario=%s AND u.rol='Voluntario'
                                  AND v.activo=1 AND u.activo=1 FOR UPDATE""", (voluntario_id,))
            else:
                cursor.execute("""SELECT v.id_voluntario FROM voluntario v JOIN usuario u ON u.id_usuario=v.id_usuario
                                  WHERE v.id_voluntario=%s AND u.id_usuario=%s AND u.rol='Voluntario'
                                  AND v.activo=1 AND u.activo=1 FOR UPDATE""", (voluntario_id,self.actor_id))
            if not cursor.fetchone():
                raise ValueError("La inscripción requiere un perfil de voluntariado activo y autorizado.")
            cursor.execute("SELECT estado, cupo, (fecha_actividad > NOW()) AS antes_inicio FROM actividad WHERE id_actividad=%s FOR UPDATE", (actividad_id,))
            actividad = cursor.fetchone()
            if actividad is None:
                raise ValueError("La actividad ya no está disponible.")
            if cancelar:
                if actividad["estado"] not in ACTIVITY_STATES[:2] or not actividad["antes_inicio"]:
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
            if not voluntario or voluntario["activo"] != 1 or actividad["estado"] != "Inscripciones abiertas" or not actividad["antes_inicio"]:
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


    LIMITES = {
        "nombre": 80, "apellido_paterno": 30, "apellido_materno": 30,
        "motivo": 200, "telefono": 20, "correo": 120, "municipio": 60,
        "disponibilidad": 120, "fuente":150, "referencia":150, "lugar": 150, "responsable": 80,
        "direccion":150,
    }
    OPCIONALES = {"apellido_materno","area_ha","detalles","direccion"}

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

    def __init__(self, modelo=None):
        super().__init__()
        self.controlador = ControladorVoltria(modelo if modelo is not None else ModeloVoltria())
        self.modelo = self.controlador.modelo
        self.title("VOLTRIA | Voluntariado ambiental")
        self.geometry("1240x780")
        self.minsize(1040, 700)
        self.estado_ventana = tk.StringVar()
        self.base = ttk.Frame(self)
        self.base.pack(fill="both", expand=True)
        self.contenido = self.base
        self.protocol("WM_DELETE_WINDOW", self.cerrar_ventana)
        self.territorio = "San Ignacio de Velasco"
        self.logo = tk.PhotoImage(file=str(LOGO_VOLTRIA))
        self.simbolo = tk.PhotoImage(width=44, height=44)
        self.tk.call(self.simbolo, "copy", self.logo, "-from", 16, 10, 148, 142, "-subsample", 3, 3)
        self.iconphoto(True, self.simbolo)
        self.configurar_estilos()
        for evento in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            self.bind_all(evento, self.rueda_voltria, add="+")
        self.salir()

    def configurar_estilos(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        estilo.configure(".", font=("Arial", 11), background="#f3f7f4", foreground="#203d32")
        estilo.configure("TFrame", background="#f3f7f4")
        estilo.configure("TNotebook", background="#f3f7f4", borderwidth=0)
        estilo.configure("TNotebook.Tab", padding=(14,7), font=("Arial",10,"bold"))
        estilo.map("TNotebook.Tab", background=[("selected",GREEN),("!selected","white")],
                   foreground=[("selected","white"),("!selected",GREEN)])
        estilo.configure("TLabel", background="#f3f7f4")
        estilo.configure("TButton", padding=(12, 8), background="#ffffff", bordercolor="#b7cdc0", relief="flat", focusthickness=0)
        estilo.map("TButton", background=[("active", "#eef5f0")])
        estilo.configure("Primary.TButton", background=GREEN, foreground="white", bordercolor=GREEN,
                         font=("Arial", 10, "bold"), padding=(13, 8))
        estilo.map("Primary.TButton", background=[("active", "#206e51")], foreground=[("active", "white")])
        estilo.configure("Title.TLabel", font=("Arial", 24, "bold"), foreground="#123b2c")
        estilo.configure("Subtitle.TLabel", font=("Arial", 10), foreground="#597368")
        estilo.configure("Section.TLabel", font=("Arial", 15, "bold"), foreground="#183e31")
        estilo.configure("TEntry", padding=(7, 5), fieldbackground="white")
        estilo.configure("TCombobox", padding=(6, 4))
        estilo.configure("Treeview", background="white", fieldbackground="white", rowheight=36,
                         bordercolor="#d5dfd6", borderwidth=1)
        estilo.configure("Treeview.Heading", background="#c9e2d4", padding=(8, 10), relief="flat",
                         foreground="#294337", font=("Arial", 10, "bold"))
        estilo.map("Treeview", background=[("selected", "#d4eadc")], foreground=[("selected", "#173f30")])
        estilo.configure("Card.TFrame", background="white")
        estilo.configure("Card.TLabel", background="white")
        estilo.configure("Link.TButton", background="white", foreground=GREEN, borderwidth=0)
        estilo.configure("Login.TCheckbutton", background="white", foreground="#426052", font=("Arial", 10))
        estilo.configure("Error.TLabel", background="white", foreground=RED, font=("Arial", 10))

    def cabecera(self):
        acento = "#f2f3e9"
        tinta = "#0b4335"
        barra = tk.Frame(self.base, bg=acento, padx=18, pady=7)
        barra.pack(fill="x")
        tk.Label(barra, image=self.simbolo, bg=acento, bd=0).pack(side="left")
        tk.Label(barra, text="VOLTRIA", font=("Arial", 18, "bold"), bg=acento, fg=tinta).pack(side="left", padx=9)
        if self.controlador.rol:
            cuenta = tk.Menubutton(barra, text=f"{self.obtener_perfil()['nombre']}  ·  {self.controlador.rol}   ▾",
                font=("Arial", 10, "bold"), bg=acento, fg=tinta, activebackground=acento,
                activeforeground=tinta, relief="flat", highlightthickness=1, highlightbackground="#72a38c",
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

        contenedor = tk.Frame(self.base, bg="#edf4ef")
        contenedor.pack(fill="both", expand=True)

        panel_izq = tk.Canvas(contenedor, bg="#0f3d2f", highlightthickness=0)
        panel_izq.pack(side="left", fill="both", expand=True)

        tarjeta = tk.Frame(contenedor, bg="white")
        tarjeta.pack(side="right", fill="y", padx=0, pady=0)

        def pintar_login(event=None):
            panel_izq.delete("all")
            ancho = max(panel_izq.winfo_width(), 1)
            alto = max(panel_izq.winfo_height(), 1)
            if not hasattr(self, "_login_original"):
                self._login_original = None
                if Image is not None:
                    try:
                        self._login_original = Image.open(FONDO_LOGIN).convert("RGB")
                    except (OSError, ValueError):
                        pass
            if self._login_original is not None:
                self._login_bg = ImageTk.PhotoImage(ImageOps.fit(
                    self._login_original, (ancho, alto), method=Image.Resampling.LANCZOS,
                    centering=(0.56, 0.50)), master=panel_izq)
                panel_izq.create_image(0, 0, image=self._login_bg, anchor="nw")
            else:
                dibujar_fondo_botanico(panel_izq)
            # Compact brand in the corner, leaving the waterfall unobstructed.
            panel_izq.create_rectangle(22, 24, 218, 82, fill="#f2f3e9", outline="")
            panel_izq.create_image(53, 53, image=self.simbolo)
            panel_izq.create_text(84, 53, text="VOLTRIA", anchor="w", fill="#123e30", font=("Arial", 19, "bold"))
            panel_izq.create_rectangle(22, alto-84, min(ancho-22, 355), alto-24, fill="#103f33", outline="")
            panel_izq.create_text(36, alto-64, text="Voluntariado ambiental", anchor="w", fill="white", font=("Arial", 14, "bold"))
            panel_izq.create_text(36, alto-42, text="San Ignacio de Velasco · Bolivia", anchor="w", fill="#d6efdf", font=("Arial", 10))

        panel_izq.bind("<Configure>", pintar_login)
        pintar_login()

        centro = ttk.Frame(tarjeta, padding=(34, 26), style="Card.TFrame")
        centro.pack(expand=True)
        ttk.Label(centro, text="Iniciar sesión", style="Card.TLabel",
                  font=("Arial", 27, "bold"), foreground="#153d30").pack(anchor="w")
        ttk.Label(centro, text="Ingresa tus credenciales para continuar.",
                  style="Card.TLabel", foreground="#61776b", font=("Arial", 10)).pack(anchor="w", pady=(4, 14))

        entradas = {}
        for campo, etiqueta in (("correo", "Correo electrónico"), ("clave", "Contraseña")):
            ttk.Label(centro, text=etiqueta, style="Card.TLabel").pack(anchor="w")
            entrada = ttk.Entry(centro, width=36, show="•" if campo == "clave" else "")
            if campo == "correo":
                entrada.insert(0, correo)
            entrada.pack(fill="x", pady=(4, 0))
            entradas[campo] = entrada
            error = tk.StringVar()
            self.errores_formulario[campo] = error
            ttk.Label(centro, textvariable=error, style="Error.TLabel", wraplength=340).pack(anchor="w", pady=(0, 8))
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

        visible = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            centro,
            text="Mostrar contraseña",
            variable=visible,
            style="Login.TCheckbutton",
            command=lambda: entradas["clave"].configure(show="" if visible.get() else "•")
        ).pack(anchor="w", pady=(0, 14))

        ttk.Button(centro, text="Iniciar sesión  →", style="Primary.TButton", command=acceder).pack(fill="x")
        ttk.Button(centro, text="Regístrate", style="Link.TButton", command=self.crear_cuenta).pack(fill="x", pady=(10, 6))
        self.aviso_formulario = tk.StringVar()
        ttk.Label(centro, textvariable=self.aviso_formulario, style="Error.TLabel", wraplength=340).pack(anchor="w", pady=(6, 0))

        if error_cierre:
            self.aviso(error_cierre)
        if mensaje:
            ttk.Label(centro, text=mensaje, style="Card.TLabel", foreground=GREEN, wraplength=340).pack(pady=(8, 0))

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

        self.formulario("Nueva cuenta de coordinación" if coordinador else "Regístrate", campos, {"correo":"@voltria.eco.bo"} if coordinador else {},
                        guardar, texto_guardar="Crear cuenta" if coordinador else "Registrarme")

    def modulos(self, actividad=None):
        vistas = {"Dashboard": self.ver_dashboard, "Gráficas ambientales": self.ver_graficas,
                  "Mapa": self.ver_mapa, "Capacitaciones": self.ver_actividades}
        if self.es_admin():
            vistas.update({"Estadísticas": self.ver_inicio,
                           "Solicitudes": self.ver_solicitudes, "Voluntarios": self.ver_voluntarios,
                           "Inscripciones": self.ver_inscripciones_gestion,
                           "Asistencia": lambda: self.ver_asistencia(actividad),
                           "Salas": self.ver_salas, "Zonas y alertas": self.ver_alertas,
                           "Reportes": self.ver_resumen, "Bitácora": self.ver_bitacora})
        elif self.controlador.rol == "Coordinador":
            vistas.update({"Agenda": self.ver_agenda, "Inscripciones": self.ver_inscripciones_gestion,
                           "Asistencia": lambda: self.ver_asistencia(actividad), "Salas": self.ver_salas})
        elif self.controlador.rol == "Voluntario":
            vistas.update({"Mi voluntariado": self.ver_agenda,
                           "Mis inscripciones": lambda: self.ver_actividades(personales=True)})
        else:
            vistas["Mi solicitud"] = self.ver_solicitudes
        return vistas

    def mostrar_panel(self, seleccion="", actividad=None):
        vistas = self.modulos(actividad)
        actual = seleccion if seleccion in vistas else "Dashboard"
        self.pestana_origen = actual
        self.limpiar()
        self.cabecera()
        coord = self.controlador.rol == "Coordinador"
        acento = COORDINADOR_ACCENT if coord else "#cce9d7"
        lateral = tk.Frame(self.base, bg="#ffffff", width=218, padx=12, pady=12,
                           highlightthickness=1, highlightbackground="#d8e5dd")
        lateral.pack(side="left", fill="y")
        lateral.pack_propagate(False)
        tk.Label(lateral,text="MI ESPACIO",bg="#ffffff",fg="#527466",
                 font=("Arial",9,"bold"),anchor="w").pack(fill="x",padx=7,pady=(0,5))
        tk.Label(lateral,text=self.controlador.rol,bg=acento,fg="#123e30",
                 font=("Arial",12,"bold"),anchor="w",padx=10,pady=7).pack(fill="x",pady=(0,9))
        pie=tk.Frame(lateral,bg="#ffffff")
        pie.pack(side="bottom",fill="x")
        tk.Button(pie,text="Mi perfil",command=self.editar_perfil,relief="flat",bg="#dfece4",
                  fg="#173f31",cursor="hand2",pady=5).pack(fill="x",pady=2)
        tk.Button(pie,text="Cerrar sesión",command=self.salir,relief="flat",bg="#e8eeea",
                  fg="#173f31",cursor="hand2",pady=5).pack(fill="x",pady=2)
        tk.Label(pie,text="VOLTRIA · FAN · 2026",bg="#ffffff",fg="#59786a",
                 font=("Arial",8)).pack(anchor="w",pady=(5,0))
        nav=tk.Canvas(lateral,bg="#ffffff",highlightthickness=0,width=190)
        scroll=ttk.Scrollbar(lateral,orient="vertical",command=nav.yview)
        scroll.pack(side="right",fill="y"); nav.pack(side="left",fill="both",expand=True)
        nav.configure(yscrollcommand=scroll.set, yscrollincrement=24)
        nav._voltria_scroll = True
        items=tk.Frame(nav,bg="#ffffff")
        ventana=nav.create_window(0,0,window=items,anchor="nw")
        items.bind("<Configure>",lambda _:nav.configure(scrollregion=nav.bbox("all")))
        nav.bind("<Configure>",lambda e:nav.itemconfigure(ventana,width=e.width))
        for nombre in vistas:
            elegido=nombre==actual
            tk.Button(items,text=("Territorio" if self.controlador.rol=="Usuario" else "Mapa y matriz") if nombre=="Mapa" else nombre,anchor="w",
                      padx=9,pady=6,relief="flat",bd=0,font=("Arial",10,"bold" if elegido else "normal"),
                      cursor="hand2",bg=acento if elegido else "#ffffff",fg="#164332",
                      activebackground=acento,activeforeground="#164332",
                      command=lambda n=nombre:self.consultar_pestana(n)).pack(fill="x",pady=1)
        self.contenido=ttk.Frame(self.base,padding=(20,14))
        self.contenido.pack(side="left",fill="both",expand=True)
        self.etiqueta_estado=ttk.Label(self.contenido,textvariable=self.estado_ventana,foreground=GREEN)
        self.etiqueta_estado.pack(side="bottom",fill="x")
        vistas[actual]()

    def rueda_voltria(self, evento):
        widget = evento.widget
        if not isinstance(widget, tk.Misc):
            return
        original = widget
        while widget is not None:
            if TkinterMapView is not None and isinstance(widget, TkinterMapView):
                return
            if isinstance(widget, (ttk.Treeview, tk.Listbox, tk.Text, ttk.Combobox)):
                return
            if getattr(widget, "_voltria_scroll", False):
                delta = getattr(evento, "delta", 0)
                boton = getattr(evento, "num", None)
                pasos = -1 if boton == 4 else 1 if boton == 5 else -int(delta/120) if abs(delta)>=120 else (-1 if delta>0 else 1 if delta<0 else 0)
                if pasos:
                    widget.yview_scroll(pasos*3, "units")
                return "break"
            widget = getattr(widget, "master", None)

    def area_desplazable(self, padre):
        marco = tk.Frame(padre,bg="#f3f7f4")
        marco.pack(fill="both",expand=True)
        lienzo = tk.Canvas(marco,bg="#f3f7f4",highlightthickness=0,yscrollincrement=24)
        barra = ttk.Scrollbar(marco,orient="vertical",command=lienzo.yview)
        barra.pack(side="right",fill="y")
        lienzo.pack(side="left",fill="both",expand=True)
        lienzo.configure(yscrollcommand=barra.set)
        lienzo._voltria_scroll=True
        interior=tk.Frame(lienzo,bg="#f3f7f4")
        ventana=lienzo.create_window(0,0,window=interior,anchor="nw")
        interior.bind("<Configure>",lambda _:lienzo.configure(scrollregion=lienzo.bbox("all")))
        lienzo.bind("<Configure>",lambda e:lienzo.itemconfigure(ventana,width=e.width))
        return interior,lienzo

    def tarjeta_redonda(self, padre, fondo="#ffffff", borde="#c8d8cf"):
        caja=tk.Canvas(padre,bg="#f3f7f4",highlightthickness=0,width=1,height=1)
        interior=tk.Frame(caja,bg=fondo)
        ventana=caja.create_window(13,13,window=interior,anchor="nw")
        def pintar(evento=None):
            w=caja.winfo_width()
            h=max(28,interior.winfo_reqheight()+26)
            if int(caja.cget("height"))!=h:
                caja.configure(height=h)
            if w<30: return
            caja.itemconfigure(ventana,width=w-26)
            caja.delete("fondo")
            y=max(h,caja.winfo_height())-2
            r=15
            caja.create_polygon(2+r,2,w-2-r,2,w-2,2,w-2,2+r,w-2,y-r,w-2,y,w-2-r,y,2+r,y,2,y,2,y-r,2,2+r,2,2,
                                smooth=True,splinesteps=24,fill=fondo,outline=borde,width=1,tags="fondo")
            caja.tag_lower("fondo")
        caja.bind("<Configure>",pintar)
        interior.bind("<Configure>",pintar)
        return caja,interior

    def icono_tarjeta(self, canvas, tipo, color):
        canvas.delete("icono")
        w=canvas.winfo_width(); x=w-65; y=38
        if tipo=="hoja":
            canvas.create_line(x,y+23,x,y-8,fill=color,width=3,tags="icono")
            canvas.create_polygon(x,y,x-25,y-9,x-29,y-29,x-7,y-24,x,y,fill="",outline=color,width=3,smooth=True,tags="icono")
            canvas.create_polygon(x,y,x+25,y-9,x+29,y-29,x+7,y-24,x,y,fill="",outline=color,width=3,smooth=True,tags="icono")
        elif tipo=="libro":
            canvas.create_rectangle(x-24,y-25,x+24,y+25,outline=color,width=3,tags="icono")
            canvas.create_line(x-14,y-12,x+14,y-12,x+14,y-12,fill=color,width=3,tags="icono")
            canvas.create_line(x-14,y,x+14,y,fill=color,width=3,tags="icono")
            canvas.create_line(x-14,y+12,x+8,y+12,fill=color,width=3,tags="icono")
        else:
            canvas.create_rectangle(x-25,y-22,x+25,y+24,outline=color,width=3,tags="icono")
            canvas.create_line(x-25,y-9,x+25,y-9,fill=color,width=3,tags="icono")
            for dx in (-14,14):
                canvas.create_line(x+dx,y-28,x+dx,y-17,fill=color,width=4,tags="icono")
            for dx in (-12,0,12):
                canvas.create_oval(x+dx-2,y+4,x+dx+2,y+8,fill=color,outline="",tags="icono")

    def accion_voluntariado_publico(self, padre):
        solicitudes = self.controlador.datos["solicitudes"]
        estado = solicitudes[0]["estado"] if solicitudes else None
        disponible = estado in (None, "Rechazada")
        ttk.Button(padre, text="Quiero ser voluntario" if disponible else "Consultar mi solicitud",
                   style="Primary.TButton", command=self.solicitar_ingreso if disponible else
                   lambda: self.consultar_pestana("Mi solicitud")).pack(side="left", padx=(0,8))

    def dashboard_publico(self):
        pagina, _ = self.area_desplazable(self.pagina("Dashboard"))
        datos = self.controlador.datos
        fondo = "#f3f7f4"
        tk.Label(pagina, text="Hola, " + datos["cuenta"]["nombre"], bg=fondo, fg=GREEN,
                 font=("Arial", 21, "bold")).pack(anchor="w", pady=(0,5))
        hero = tk.Frame(pagina, bg="#154d3d", padx=20, pady=17)
        hero.pack(fill="x", pady=(0,14))
        tk.Label(hero, text="Conoce la situación. Sé parte del cambio.", bg=GREEN, fg="white",
                 font=("Arial",18,"bold"), anchor="w", justify="left", wraplength=700).pack(fill="x")
        tk.Label(hero, text="Los incendios y las quemas afectan los bosques, la biodiversidad y las comunidades. "
                 "VOLTRIA facilita la formación y la participación ambiental organizada en San Ignacio de Velasco.",
                 bg=GREEN, fg="#dcefe4", font=("Arial",11), wraplength=680, justify="left",anchor="w").pack(fill="x",pady=(6,12))
        botones = tk.Frame(hero,bg=GREEN); botones.pack(anchor="w")
        self.accion_voluntariado_publico(botones)
        ttk.Button(botones,text="Explorar datos ambientales",command=lambda:self.consultar_pestana("Gráficas ambientales")).pack(side="left")
        ttk.Label(pagina,text="La situación ambiental en cifras",style="Section.TLabel").pack(anchor="w")
        ttk.Label(pagina,text="Series históricas en hectáreas · Selecciona una tarjeta para explorar sus datos y fuentes.",
                  style="Subtitle.TLabel").pack(anchor="w",pady=(2,8))
        resumen=tk.Frame(pagina,bg=fondo); resumen.pack(fill="x",pady=(0,14))
        for col,(region,serie) in enumerate(HECTAREAS.items()):
            resumen.columnconfigure(col,weight=1,uniform="publico")
            caja, interior=self.tarjeta_redonda(resumen)
            caja.grid(row=0,column=col,sticky="nsew",padx=(0,8) if col<2 else 0)
            ultimo=max(serie)
            tk.Label(interior,text=region,bg="white",fg=GREEN,font=("Arial",10,"bold"),wraplength=180,justify="left").pack(anchor="w")
            tk.Label(interior,text=cifra(serie[ultimo])+" ha",bg="white",fg=GREEN,font=("Arial",16,"bold")).pack(anchor="w")
            tk.Label(interior,text=f"Último año de la serie: {ultimo}",bg="white",fg="#597368",font=("Arial",9)).pack(anchor="w")
            mini=tk.Canvas(interior,bg="white",height=63,width=1,highlightthickness=0); mini.pack(fill="x",pady=5)
            mini.bind("<Configure>",lambda e,ss=serie:grafica_ambiental(e.widget,ss,len(ss)-1,mini=True))
            def abrir(r=region):
                self.territorio=r; self.consultar_pestana("Gráficas ambientales")
            ttk.Button(interior,text="Ver gráfica y fuente",command=abrir).pack(fill="x")
        ttk.Label(pagina,text="¿Cómo puedes contribuir?",style="Section.TLabel").pack(anchor="w",pady=(0,7))
        pasos=tk.Frame(pagina,bg=fondo); pasos.pack(fill="x",pady=(0,12))
        for i,(titulo,detalle) in enumerate((
            ("01 · Solicita tu ingreso","Envía tu solicitud. Administración revisará tu incorporación."),
            ("02 · Capacítate","Aprende sobre prevención, educación ambiental y participación comunitaria."),
            ("03 · Colabora","Participa en actividades autorizadas y seguras, según tu formación y disponibilidad."))):
            pasos.columnconfigure(i,weight=1,uniform="pasos")
            caja,interior=self.tarjeta_redonda(pasos)
            caja.grid(row=0,column=i,sticky="nsew",padx=(0,8) if i<2 else 0)
            tk.Label(interior,text=titulo,bg="white",fg=GREEN,font=("Arial",11,"bold")).pack(anchor="w")
            texto=tk.Label(interior,text=detalle,bg="white",fg="#49695e",font=("Arial",10),justify="left",anchor="w",wraplength=180)
            texto.pack(fill="x",pady=(6,0)); interior.bind("<Configure>",lambda e,w=texto:w.configure(wraplength=max(100,e.width-4)),add="+")
        abiertas=[a for a in datos["actividades"].values() if a["estado"]=="Inscripciones abiertas" and str(a["fecha"])[:16]>datetime.now().strftime("%Y-%m-%d %H:%M")]
        cupos=sum(max(0,a["cupo"]-a["inscritos"]) for a in abiertas)
        ttk.Label(pagina,text="Oportunidades de formación",style="Section.TLabel").pack(anchor="w",pady=(0,6))
        banda=tk.Frame(pagina,bg=fondo); banda.pack(fill="x",pady=(0,9))
        self.tarjetas_indicadores(banda,[("Capacitaciones abiertas",len(abiertas)),("Cupos disponibles",cupos),
            ("Mi solicitud",datos["solicitudes"][0]["estado"] if datos["solicitudes"] else "Sin enviar")])
        ttk.Label(pagina,text="Los cupos corresponden a los registros del sistema; las series ambientales son independientes.",style="Subtitle.TLabel").pack(anchor="w",pady=(0,6))
        acciones=ttk.Frame(pagina); acciones.pack(fill="x",pady=(0,10))
        self.accion_voluntariado_publico(acciones)
        ttk.Button(acciones,text="Ver capacitaciones",command=lambda:self.consultar_pestana("Capacitaciones")).pack(side="left",padx=4)
        ttk.Button(acciones,text="Conocer el municipio",command=lambda:self.consultar_pestana("Mapa")).pack(side="left",padx=4)

    def ver_dashboard(self):
        if self.controlador.rol == "Usuario":
            return self.dashboard_publico()
        exterior=self.pagina("Dashboard")
        pagina,visor=self.area_desplazable(exterior)
        datos = self.controlador.datos
        rol = self.controlador.rol
        perfil = self.obtener_perfil()
        actividades = datos["actividades"]
        registros = datos["registros"]
        confirmadas = [r for r in registros if r["estado"] == "Confirmada"]
        asistencias = [r for r in confirmadas if r["asistencia"] == "Asistió"]
        salas = datos["salas"]
        genero = str(perfil.get("genero", "")).strip().lower()
        saludo = "Bienvenida" if genero.startswith("f") else "Bienvenido" if genero.startswith("m") else "Bienvenido/a"
        nombre = perfil.get("nombre", datos["cuenta"].get("nombre", ""))
        cab = tk.Frame(pagina, bg="#f3f7f4")
        cab.pack(fill="x",pady=(2,12))
        tk.Label(cab, text=f"{saludo}, {nombre}", font=("Arial",21,"bold"), fg="#133e31",bg="#f3f7f4").pack(side="left")
        ttk.Button(cab,text="Mapa y matriz",command=lambda: self.consultar_pestana("Mapa")).pack(side="right")
        ttk.Button(cab,text="Gráficas ambientales",style="Primary.TButton",
                   command=lambda: self.consultar_pestana("Gráficas ambientales")).pack(side="right",padx=8)

        def abrir_serie(nombre):
            self.territorio=nombre
            self.consultar_pestana("Gráficas ambientales")

        tk.Label(pagina,text="Superficie quemada por año",font=("Arial",13,"bold"),bg="#f3f7f4",fg=GREEN).pack(anchor="w",pady=(2,6))
        resumen = tk.Frame(pagina,bg="#f3f7f4")
        resumen.pack(fill="x",pady=(0,4))
        for columna,(region,serie) in enumerate(HECTAREAS.items()):
            resumen.columnconfigure(columna,weight=1,uniform="territorios")
            caja, interior = self.tarjeta_redonda(resumen,"white","#d7e5dc")
            caja.grid(row=0,column=columna,sticky="nsew",padx=(0,8) if columna<2 else 0)
            tk.Label(interior,text=region+"  ↗",font=("Arial",11,"bold"),bg="white",fg=GREEN).pack(anchor="w")
            ultimo=max(serie)
            tk.Label(interior,text=f"{ultimo}   ·   {cifra(serie[ultimo])} ha",font=("Arial",10),bg="white",fg="#49695e").pack(anchor="w")
            mini = tk.Canvas(interior, bg="white", height=50,width=1,highlightthickness=0)
            mini.pack(fill="x",pady=(4,0))
            mini.bind("<Configure>",lambda e,s=serie: grafica_ambiental(e.widget,s,len(s)-1,mini=True))
            for widget in [caja,interior,*interior.winfo_children()]:
                widget.configure(cursor="hand2")
                widget.bind("<Button-1>",lambda e,n=region: abrir_serie(n))

        total_actividades = len(actividades)
        total_confirmadas = len(confirmadas)
        total_asistencias = len(asistencias)
        indicadores = [
            ("Capacitaciones", str(total_actividades)),
            ("Confirmadas", str(total_confirmadas)),
            ("Asistencias", str(total_asistencias)),
            ("Salas activas", str(sum(bool(r["activo"]) for r in salas.values())))
        ]
        if rol == "Usuario":
            abiertas = [a for a in actividades.values() if a["estado"]=="Inscripciones abiertas" and str(a["fecha"])[:16] > datetime.now().strftime("%Y-%m-%d %H:%M")]
            indicadores = [("Capacitaciones abiertas",len(abiertas)),
                           ("Cupos disponibles",sum(max(0,a["cupo"]-a["inscritos"]) for a in abiertas)),
                           ("Mi solicitud",datos["solicitudes"][0]["estado"] if datos["solicitudes"] else "Sin enviar")]
        elif rol == "Voluntario":
            indicadores = [("Mis confirmadas",total_confirmadas),("Mis asistencias",total_asistencias),
                           ("Capacitaciones abiertas",sum(a["estado"]=="Inscripciones abiertas" for a in actividades.values()))]

        tk.Label(pagina,text="Mis indicadores" if rol=="Voluntario" else "Indicadores de coordinación" if rol=="Coordinador" else "Indicadores de gestión",bg="#f3f7f4",fg="#164332",
                 font=("Arial",13,"bold")).pack(anchor="w",pady=(14,0))
        banda = tk.Frame(pagina, bg="#f3f7f4")
        banda.pack(fill="x", pady=(12, 12))
        self.tarjetas_indicadores(banda, indicadores)

        cuerpo = tk.Frame(pagina, bg="#f3f7f4")
        cuerpo.pack(fill="x",pady=(0,12))
        cuerpo.columnconfigure(0,weight=3,uniform="dash")
        cuerpo.columnconfigure(1,weight=2,uniform="dash")
        caja_graf,card_graf=self.tarjeta_redonda(cuerpo)
        caja_graf.grid(row=0,column=0,sticky="nsew",padx=(0,10))
        tk.Label(card_graf, text="Participación por fecha", bg="white", fg="#143c2e",
                 font=("Arial", 14, "bold")).pack(anchor="w")
        tk.Label(card_graf, text="Últimas seis fechas registradas",
                 bg="white", fg="#667d73", font=("Arial", 10)).pack(anchor="w", pady=(2, 10))

        graf = tk.Canvas(card_graf, bg="#fbfcfb", height=245, highlightthickness=0)
        graf.pack(fill="x")

        fechas = sorted({str(a["fecha"])[:10] for a in actividades.values()})
        if not fechas:
            fechas = [date.today().isoformat()]
        etiquetas = fechas[-6:]
        base = {f: 0 for f in etiquetas}
        cap = base.copy()
        conf = base.copy()
        asis = base.copy()

        actividades_por_id = {str(k): v for k, v in actividades.items()}
        for a in actividades.values():
            f = str(a["fecha"])[:10]
            if f in cap:
                cap[f] += 1
        for r in confirmadas:
            actividad = actividades_por_id.get(str(r["id_actividad"])) or actividades.get(r["id_actividad"])
            if not actividad:
                continue
            f = str(actividad["fecha"])[:10]
            if f in conf:
                conf[f] += 1
                if r["asistencia"] == "Asistió":
                    asis[f] += 1

        def redibujar_grafico(event=None):
            dibujar_serie(
                graf,
                [f[8:10]+"/"+f[5:7] for f in etiquetas],
                [
                    ("Capacitaciones", "#197552", [cap[e] for e in etiquetas]),
                    ("Confirmadas", "#2f86a6", [conf[e] for e in etiquetas]),
                    ("Asistencias", "#c28a2f", [asis[e] for e in etiquetas]),
                ],
            )

        graf.bind("<Configure>", redibujar_grafico)
        redibujar_grafico()

        caja_mapa,card_mapa=self.tarjeta_redonda(cuerpo)
        caja_mapa.grid(row=0,column=1,sticky="nsew")
        tk.Label(card_mapa, text="Mapa del proyecto", bg="white", fg="#143c2e",
                 font=("Arial", 13, "bold")).pack(anchor="w")
        tk.Label(card_mapa, text="San Ignacio de Velasco",
                 bg="white", fg="#667d73", font=("Arial", 10)).pack(anchor="w", pady=(2, 10))

        puntos = []
        try:
            if self.controlador.rol != "Usuario":
                puntos = self.modelo.puntos_mapa()
        except Exception:
            puntos = []

        if TkinterMapView is not None:
            mapa = TkinterMapView(card_mapa, width=100, height=245, corner_radius=0)
            mapa.pack(fill="both", expand=True)
            mapa.set_position(-16.378, -60.965)
            mapa.set_zoom(13)
            ubicaciones = set()
            for punto in puntos:
                try:
                    lat = float(punto["latitud"])
                    lon = float(punto["longitud"])
                except Exception:
                    continue
                if (lat,lon) in ubicaciones:
                    continue
                ubicaciones.add((lat,lon))
                color = {"Sala":"#286c98","Capacitación":"#28714e","Alerta":"#c87919"}.get(punto.get("capa"),"#385d69")
                mapa.set_marker(lat, lon, marker_color_circle=color, marker_color_outside=color)
            tk.Label(card_mapa,text="© OpenStreetMap contributors",bg="white",fg="#667d73",font=("Arial",8)).pack(anchor="w")
        else:
            vista = tk.Canvas(card_mapa, bg="#f1f8f3",height=245,width=1,highlightthickness=0)
            vista.pack(fill="both",expand=True)
            def mini_matriz(evento):
                vista.delete("all")
                matriz, limites = matriz_geografica(puntos)
                if not limites:
                    dibujar_mapa(vista)
                    return
                dx,dy = evento.width/10,(evento.height-30)/6
                for f,fila in enumerate(matriz):
                    for c,celda in enumerate(fila):
                        color=("#e4efe8","#b6dfc9","#76c79b","#329566","#125840")[min(4,len(celda))]
                        vista.create_rectangle(c*dx,f*dy,(c+1)*dx,(f+1)*dy,fill=color,outline="white")
                        if celda:
                            vista.create_text((c+.5)*dx,(f+.5)*dy,text=len(celda),fill="white" if len(celda)>2 else GREEN)
                vista.create_text(evento.width/2,evento.height-14,text="Registros por celda · 6 × 10",fill=GREEN)
            vista.bind("<Configure>",mini_matriz)

        ttk.Button(card_mapa,text="Explorar mapa y matriz",command=lambda:self.consultar_pestana("Mapa")).pack(fill="x",pady=(5,0))
        accesos = ttk.Frame(pagina)
        accesos.pack(fill="x",pady=(0,10))
        modulos = [m for m in self.modulos() if m not in ("Dashboard","Gráficas ambientales","Mapa")]
        for i, nombre_modulo in enumerate(modulos):
            accesos.columnconfigure(i%3,weight=1,uniform="accesos")
            ttk.Button(accesos,text=nombre_modulo,command=lambda n=nombre_modulo:self.consultar_pestana(n)).grid(
                row=i//3,column=i%3,sticky="ew",padx=4,pady=4)

    def ver_graficas(self):
        pagina = self.pagina("Gráficas ambientales")
        cab = ttk.Frame(pagina)
        cab.pack(fill="x")
        ttk.Label(cab, text="Superficie quemada", style="Title.TLabel").pack(side="left")
        if self.controlador.rol == "Usuario":
            solicitudes = self.controlador.datos["solicitudes"]
            estado = solicitudes[0]["estado"] if solicitudes else None
            if estado in (None, "Rechazada"):
                ttk.Button(cab, text="Solicitar voluntariado", command=self.solicitar_ingreso).pack(side="right")
            else:
                ttk.Button(cab, text="Mi solicitud", command=lambda: self.consultar_pestana("Mi solicitud")).pack(side="right")
        elif self.es_admin():
            ttk.Button(cab, text="Estadísticas de voluntariado", command=lambda: self.consultar_pestana("Estadísticas")).pack(side="right")
        else:
            destino = "Agenda" if self.gestiona_jornadas() else "Mi voluntariado"
            ttk.Button(cab, text=destino, command=lambda: self.consultar_pestana(destino)).pack(side="right")
        botones = ttk.Frame(pagina)
        botones.pack(fill="x", pady=(12, 9))
        territorio = tk.StringVar(value=self.territorio)
        mensual = tk.BooleanVar(value=False)
        for nombre in HECTAREAS:
            tk.Radiobutton(botones, text=nombre, variable=territorio, value=nombre, indicatoron=False,
                           font=("Arial",10,"bold"), bg="white",fg=GREEN,selectcolor="#c4ecd5",
                           activebackground="#ddf4e7", relief="flat", borderwidth=0, padx=14, pady=9,
                           cursor="hand2", command=lambda: elegir(True)).pack(side="left",padx=(0,5))
        meses = ttk.Checkbutton(botones, text="Ene–sep 2024", variable=mensual, command=lambda: elegir(False))
        filtros = ttk.Frame(pagina)
        filtros.pack(fill="x",pady=(0,10))
        desde, hasta = tk.StringVar(), tk.StringVar()
        selectores = []
        for titulo, variable in (("Desde",desde), ("Hasta",hasta)):
            ttk.Label(filtros,text=titulo).pack(side="left",padx=(0,5))
            combo = ttk.Combobox(filtros, width=7, state="readonly", textvariable=variable)
            combo.pack(side="left", padx=(0,12))
            combo.bind("<<ComboboxSelected>>",lambda e,v=variable: filtrar(v))
            selectores.append(combo)
        ttk.Button(filtros,text="Todo el período",command=lambda: elegir(False)).pack(side="left")
        def abrir_fuente():
            if mensual.get():
                url = "https://sumandovoces.com.bo/wp-content/uploads/2024/10/REPORTE_INCENDIOS_2024.pptx.pdf#page=2"
            elif self.territorio=="Bolivia":
                url = "https://www.planificacion.gob.bo/uploads/Plan_prevencion_IF_2026.pdf#page=8"
            elif self.territorio=="Santa Cruz" and list(visible)[indice]==2025:
                url = "https://contactoconstruccion.com/santa-cruz-registro-347-259-hectareas-quemadas-en-2025/"
            else:
                pagina_ice = 4 if self.territorio=="San Ignacio de Velasco" else 1
                url = f"https://ice.santacruz.gob.bo/uploads/INCENDIOS_FORESTALES_EN_SANTA_CRUZ_386a1aa88e.pdf#page={pagina_ice}"
            webbrowser.open(url)
        ttk.Button(filtros,text="Abrir fuente", command=abrir_fuente).pack(side="right",padx=(6,0))
        ttk.Button(filtros,text="Ver cifras",command=lambda: self.ver_detalle(
            territorio.get() + (" · meses de 2024" if mensual.get() else " · años"),
            "\n".join(f"H({t}) = {cifra(v)} ha" for t,v in visible.items())+"\n\n"+fuente.get())).pack(side="right")
        cuadro = tk.Frame(pagina, bg="white",padx=16,pady=12, highlightbackground="#dce7df",highlightthickness=1)
        cuadro.pack(fill="both",expand=True)
        valor = tk.StringVar()
        explicacion = tk.StringVar()
        fuente = tk.StringVar()
        corte = tk.StringVar()
        fila = tk.Frame(cuadro, bg="white")
        fila.pack(fill="x")
        tk.Label(fila,textvariable=valor, font=("Arial",17,"bold"),bg="white",fg=GREEN).pack(side="left")
        for texto,paso in (("Siguiente  ›",1),("‹  Anterior",-1)):
            ttk.Button(fila,text=texto,command=lambda n=paso: mover(n)).pack(side="right",padx=2)
        tk.Label(cuadro,textvariable=explicacion,font=("Arial",10),fg="#537267",bg="white").pack(anchor="w",pady=(4,0))
        graf = tk.Canvas(cuadro, bg="white", width=1,height=140,highlightthickness=0,cursor="crosshair",takefocus=True)
        graf.pack(fill="both", expand=True)
        tk.Label(cuadro,textvariable=fuente,fg="#527065",bg="white",font=("Arial",9),anchor="w",justify="left",wraplength=695).pack(fill="x")
        tk.Label(pagina, textvariable=corte, bg="#e0f1e8", fg="#194d39", font=("Arial",10),
                 justify="left",anchor="w",padx=12,pady=9,wraplength=690).pack(fill="x",pady=(9,0))
        visible, puntos = {}, []
        indice = 0

        def redibujar(evento=None):
            if visible:
                puntos[:] = grafica_ambiental(graf,visible,indice)

        def seleccionar(i):
            nonlocal indice
            indice = min(max(i,0),len(visible)-1)
            t,v = list(visible.items())[indice]
            valor.set(f"H({t}) = {cifra(v)} ha")
            unidad = "mes de 2024" if mensual.get() else "año"
            explicacion.set(f"t = {unidad}   ·   H(t) = superficie quemada en hectáreas   ·   Elige un punto para consultar su valor.")
            redibujar()

        def mover(paso):
            seleccionar(indice + paso)

        def filtrar(cambio):
            datos = MESES_BOLIVIA if mensual.get() else HECTAREAS[territorio.get()]
            etiquetas = list(map(str,datos))
            a, b = etiquetas.index(desde.get()), etiquetas.index(hasta.get())
            if a>b:
                if cambio is desde:
                    b=a
                    hasta.set(desde.get())
                else:
                    a=b
                    desde.set(hasta.get())
            visible.clear()
            visible.update(list(datos.items())[a:b+1])
            seleccionar(len(visible)-1)

        def elegir(cambiar_zona):
            self.territorio = territorio.get()
            if cambiar_zona:
                mensual.set(False)
            if self.territorio == "Bolivia":
                meses.pack(side="right")
            else:
                meses.pack_forget()
            etiquetas = list(MESES_BOLIVIA if mensual.get() else HECTAREAS[self.territorio])
            for combo in selectores:
                combo.configure(values=etiquetas)
            desde.set(etiquetas[0])
            hasta.set(etiquetas[-1])
            fuente.set("Fundación TIERRA · Enero a septiembre de 2024, p. 2. Cifras mensuales redondeadas." if mensual.get() else FUENTES_SERIE[self.territorio])
            corte.set("Reportes parciales   ·   "+CORTES[self.territorio])
            filtrar(desde)

        def apuntar(evento):
            if puntos:
                i = min(range(len(puntos)), key=lambda j: abs(puntos[j][0]-evento.x))
                if i!=indice:
                    seleccionar(i)
        graf.bind("<Configure>",redibujar)
        graf.bind("<Motion>",apuntar)
        graf.bind("<Button-1>",lambda e: (graf.focus_set(), apuntar(e)))
        graf.bind("<Left>",lambda e: mover(-1))
        graf.bind("<Right>",lambda e: mover(1))
        elegir(True)

    def ver_inicio(self):
        if not self.es_admin():
            return self.ver_graficas()
        pagina = self.pagina("Estadísticas")
        ttk.Label(pagina, text="Estadísticas de voluntariado",style="Title.TLabel").pack(anchor="w")
        cab = ttk.Frame(pagina)
        cab.pack(fill="x",pady=8)
        datos = self.controlador.datos
        actividades = datos["actividades"]
        anios = sorted({str(a["fecha"])[:4] for a in actividades.values()}, reverse=True)
        inicial = next(iter(anios), str(date.today().year))
        anio = tk.StringVar(value=inicial)
        zona = tk.StringVar(value="Todas las zonas")
        modo = tk.StringVar(value="Por día")
        for variable, opciones, ancho in ((modo, ["Por día","Por mes"], 10),(anio, anios or [inicial], 6),
                                         (zona, ["Todas las zonas", *sorted(set(a["zona"] for a in actividades.values()))], 19)):
            filtro = ttk.Combobox(cab, textvariable=variable, values=opciones,state="readonly",width=ancho)
            filtro.pack(side="left",padx=3)
            filtro.bind("<<ComboboxSelected>>",lambda _: actualizar())
        tarjetas = tk.Frame(pagina, bg="#f3f7f4")
        tarjetas.pack(fill="x")
        cuerpo = tk.Frame(pagina, bg="#f3f7f4")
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
        graf = bloque(0, "Evolución de participación", "Por fecha de capacitación")
        mapa = bloque(1, "Territorio del proyecto", "San Ignacio de Velasco · Santa Cruz")
        leyenda = tk.Frame(pagina, bg="#f3f7f4")
        leyenda.pack(fill="x")
        def numeros():
            etiquetas, series = contenido_grafica()
            texto = "\n".join(f"{mes}     " + "     ".join(f"{nombre}: {cifra(valores[i])}" for nombre, color, valores in series)
                               for i, mes in enumerate(etiquetas))
            self.ver_detalle("Valores del periodo · " + anio.get(), texto)
        ttk.Button(leyenda, text="Ver cifras", command=numeros).pack(side="right")
        ttk.Button(leyenda,text="Crear coordinador",command=lambda: self.crear_cuenta(coordinador=True)).pack(side="right",padx=4)
        fuente = tk.StringVar(value="Fuente: VOLTRIA · Conteo por fecha de capacitación.")
        tk.Label(leyenda, textvariable=fuente, bg="#f3f7f4", fg="#496055", font=("Arial", 9),
                 anchor="w", wraplength=460, justify="left").pack(side="left")
        def contenido_grafica():
            ids = {i for i,a in actividades.items() if str(a["fecha"])[:4]==anio.get()
                   and (zona.get()=="Todas las zonas" or zona.get()==a["zona"])}
            etiquetas,indices,clave=periodos_participacion([actividades[i] for i in ids],anio.get(),modo.get())
            inscritos,asistentes=[0]*len(etiquetas),[0]*len(etiquetas)
            for r in datos["registros"]:
                if r["id_actividad"] in ids and r["estado"]=="Confirmada":
                    pos=indices[clave(str(actividades[r["id_actividad"]]["fecha"]))]
                    inscritos[pos]+=1; asistentes[pos]+=int(r["asistencia"]=="Asistió")
            return etiquetas, [("Confirmadas", "#14755c", inscritos), ("Asistencias", "#976014", asistentes)]
        def redibujar(evento=None):
            etiquetas, series = contenido_grafica()
            dibujar_serie(graf, etiquetas, series)
        def actualizar():
            for hijo in tarjetas.winfo_children():
                hijo.destroy()
            _, series = contenido_grafica()
            i, a = (sum(serie[2]) for serie in series)
            total = sum(str(f["fecha"])[:4]==anio.get() and (zona.get()=="Todas las zonas" or zona.get()==f["zona"]) for f in actividades.values())
            resumen = [("Capacitaciones", str(total)), ("Confirmadas", str(i)), ("Asistencias", str(a))]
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
        pagina = self.pagina("Agenda" if coordina else "Mi voluntariado")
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
        banda=tk.Frame(pagina,bg="#f3f7f4")
        banda.pack(fill="x",pady=(0,18))
        self.tarjetas_indicadores(banda,tarjetas)
        anios=sorted({str(actividades[r["id_actividad"]]["fecha"])[:4] for r in confirmadas},reverse=True)
        periodo=tk.StringVar(value=anios[0] if anios else str(date.today().year))
        modo=tk.StringVar(value="Por día")
        bloque=tk.Frame(pagina,bg="white",highlightthickness=1,highlightbackground="#d8e4dc",padx=10,pady=6)
        bloque.pack(fill="x",pady=(0,10))
        titulo=tk.Frame(bloque,bg="white");titulo.pack(fill="x")
        tk.Label(titulo,text="Evolución de participación" if coordina else "Mi participación",bg="white",fg=GREEN,font=("Arial",12,"bold")).pack(side="left")
        filtro=ttk.Combobox(titulo,textvariable=periodo,values=anios or [periodo.get()],state="readonly",width=7)
        filtro.pack(side="right")
        filtro_modo=ttk.Combobox(titulo,textvariable=modo,values=("Por día","Por mes"),state="readonly",width=10);filtro_modo.pack(side="right",padx=4)
        graf=tk.Canvas(bloque,bg="white",height=155,highlightthickness=0)
        graf.pack(fill="x")
        def actualizar_grafica(evento=None):
            eventos=[actividades[r['id_actividad']] for r in confirmadas]
            etiquetas,indices,clave=periodos_participacion(eventos,periodo.get(),modo.get())
            ins,asis=[0]*len(etiquetas),[0]*len(etiquetas)
            for r in confirmadas:
                fecha=str(actividades[r["id_actividad"]]["fecha"])
                if fecha[:4]==periodo.get():
                    pos=indices[clave(fecha)];ins[pos]+=1;asis[pos]+=int(r["asistencia"]=="Asistió")
            dibujar_serie(graf,etiquetas,[("Confirmadas","#197552",ins),("Asistencias","#a16b26",asis)])
        graf.bind("<Configure>",actualizar_grafica)
        filtro.bind("<<ComboboxSelected>>",actualizar_grafica)
        filtro_modo.bind("<<ComboboxSelected>>",actualizar_grafica)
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
        paleta=[("#14523e","#e1f3e7","#c9e6d5"),("#1c5545","white","#d7e5dc")]
        if self.controlador.rol=="Coordinador":
            paleta=[("#11563c","#bdf4db","#79d4ad"),("#155c4a","#d2eee5","#a9d6c5"),("#205b4c","#dcece5","#b7d5c8")]
        for i,(titulo,valor) in enumerate(indicadores):
            fg,fondo,borde=paleta[i%len(paleta)]
            marco.columnconfigure(i,weight=1,uniform="indicador")
            caja,cuerpo=self.tarjeta_redonda(marco,fondo,borde)
            caja.grid(row=0,column=i,sticky="nsew",padx=(0,10) if i<len(indicadores)-1 else 0)
            tk.Label(cuerpo,text=titulo,bg=fondo,fg=fg,font=("Arial",10,"bold"),anchor="w").pack(fill="x",pady=(1,5))
            tk.Label(cuerpo,text=str(valor),bg=fondo,fg=fg,font=("Arial",24,"bold"),anchor="w").pack(fill="x",pady=(0,3))


    def ver_mapa(self):
        if self.controlador.rol == "Usuario":
            pagina = self.pagina("Mapa")
            ttk.Label(pagina,text="Conoce el territorio",style="Title.TLabel").pack(anchor="w")
            ttk.Label(pagina,text="San Ignacio de Velasco · Santa Cruz · Bolivia",style="Subtitle.TLabel").pack(anchor="w",pady=(4,10))
            mapa_publico=tk.Canvas(pagina,bg="white",highlightthickness=0)
            mapa_publico.pack(fill="both",expand=True)
            mapa_publico.bind("<Configure>",lambda e:dibujar_mapa(e.widget))
            ttk.Button(pagina,text="Explorar San Ignacio en Google Maps",command=lambda:webbrowser.open(
                "https://www.google.com/maps/search/?api=1&query=San+Ignacio+de+Velasco+Bolivia")).pack(anchor="w",pady=9)
            return
        pagina = self.pagina("Mapa")
        ttk.Label(pagina, text="Mapa y matriz", style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina, text="San Ignacio de Velasco   ·   Ubicaciones de demostración").pack(anchor="w")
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
        for variable, opciones in [(zona, ["Todas las zonas", *zonas])] + ([(capa, ["Todas las capas", "Alerta", "Capacitación", "Sala"])] if self.gestiona_jornadas() else []):
            selector = ttk.Combobox(barra, textvariable=variable, values=opciones, state="readonly", width=19)
            selector.pack(side="left", padx=3)
            selector.bind("<<ComboboxSelected>>", lambda _: pintar())
        estado = tk.StringVar()
        detalle = tk.StringVar()
        seleccionados = []
        mapa = None
        vistas = ttk.Notebook(pagina)
        vistas.pack(fill="both", expand=True, pady=(3,5))
        geografico = ttk.Frame(vistas)
        panel = ttk.Frame(vistas)
        if TkinterMapView is not None:
            vistas.add(geografico, text="Mapa geográfico")
            mapa = TkinterMapView(geografico, corner_radius=0, height=180, width=1)
            mapa.pack(fill="both", expand=True)
            mapa.set_position(*centro)
            mapa.set_zoom(13)
            ttk.Label(geografico, text="© OpenStreetMap contributors   ·   Verde: capacitación    Azul: sala    Naranja: alerta    Gris: compartido",
                      style="Subtitle.TLabel").pack(anchor="w")
        else:
            vistas.add(geografico, text="Plano de coordenadas")
            plano = tk.Canvas(geografico, height=155, width=1, bg="white",highlightthickness=0)
            plano.pack(fill="both",expand=True)
            ttk.Label(geografico, text="Latitud y longitud   ·   Verde: capacitación    Azul: sala    Naranja: alerta    Gris: compartido",
                      style="Subtitle.TLabel").pack(anchor="w")
        vistas.add(panel, text="Matriz 6 × 10")
        if mapa is None and puntos:
            vistas.select(panel)
        mensaje = tk.StringVar()
        lienzo = tk.Canvas(panel, bg="white", height=145, width=1, highlightthickness=0)
        lienzo.pack(fill="both", expand=True)
        ttk.Label(panel, textvariable=mensaje, style="Subtitle.TLabel").pack(anchor="w",pady=3)
        matriz = []
        celdas = {}
        limites = None
        if puntos:
            _, limites = matriz_geografica(puntos)

        def mostrar_matriz(evento=None):
            lienzo.delete("all")
            ancho, alto = lienzo.winfo_width(), lienzo.winfo_height()
            if ancho<150 or alto<60:
                return
            if not celdas:
                texto = "Tu perfil permite explorar el territorio en Google Maps." if self.controlador.rol=="Usuario" else "Sin ubicaciones para esta selección."
                lienzo.create_text(ancho/2, alto/2, text=texto, fill=GREEN, font=("Arial",11))
                mensaje.set("La matriz cuenta los registros con coordenadas visibles para tu perfil.")
                return
            dx,dy = (ancho-46)/10, (alto-28)/6
            elegida = celdas.get(id(actual()))
            for c in range(10):
                lienzo.create_text(38+(c+.5)*dx,12,text=c+1,fill="#486459",font=("Arial",9,"bold"))
            for f,fila in enumerate(matriz):
                y=23+f*dy
                lienzo.create_text(18,y+dy/2,text=f+1,fill="#486459",font=("Arial",9,"bold"))
                for c,celda in enumerate(fila):
                    x=38+c*dx
                    n=len(celda)
                    color = ("#f0f5f2","#c5ead4","#86d0a6","#34966b","#125840")[min(n,4)]
                    activo = elegida == (f,c)
                    etiqueta = f"celda_{f}_{c}"
                    lienzo.create_rectangle(x+1,y+1,x+dx-1,y+dy-1,fill=color,
                        outline="#e38a2b" if activo else "white",width=3 if activo else 1,tags=etiqueta)
                    lienzo.create_text(x+dx/2,y+dy/2,text=n,fill="white" if n>=3 else "#365c4c",
                                       font=("Arial",9,"bold"),tags=etiqueta)

            if elegida is None:
                mensaje.set("Filas de norte a sur y columnas de oeste a este. Pulsa una celda para ver sus registros.")
            else:
                f,c=elegida
                mensaje.set(f"M[{f+1}, {c+1}] = {len(matriz[f][c])}   ·   Pulsa de nuevo para recorrer los registros de la celda.")

        def abrir_celda(f,c):
            celda=matriz[f][c]
            if not celda:
                lista.selection_clear(0,"end")
                detalle.set("")
                mostrar_matriz()
                mensaje.set(f"M[{f+1}, {c+1}] = 0   ·   Celda sin registros.")
                return
            indices = [posiciones[id(p)] for p in celda]
            abrir_grupo({"indices":indices})
            if mapa:
                mapa.set_position(*coordenadas(actual()))
                mapa.set_zoom(16)

        def pulsar_celda(evento):
            for tag in lienzo.gettags("current"):
                if tag.startswith("celda_"):
                    _,f,c = tag.split("_")
                    abrir_celda(int(f),int(c))
                    break

        lienzo.bind("<Button-1>",pulsar_celda)
        lienzo.bind("<Configure>",mostrar_matriz)
        def cambiar_vista(evento):
            if vistas.select()==str(panel):
                mostrar_matriz()
            elif mapa is None:
                dibujar_plano()
        vistas.bind("<<NotebookTabChanged>>",cambiar_vista)
        posiciones = {}
        ttk.Label(pagina, textvariable=estado).pack(anchor="w")
        lista = tk.Listbox(pagina, height=4, exportselection=False, bg="white", fg="#203d32", selectbackground="#c8f0df", selectforeground="#10372d", relief="flat", highlightthickness=1, highlightbackground="#d4dfd9", font=("Arial",10))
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
            mostrar_matriz()
            if mapa is None:
                dibujar_plano()
            p = actual()
            if not p:
                detalle.set("")
                return
            coords = coordenadas(p)
            detalle.set(f'{p["titulo"]} · {p["zona"]} · {p["estado"]} · {p["referencia"]} · ' + (str(coords) if coords else "Sin coordenadas"))
            if mapa and coords and centrar:
                mapa.set_position(*coords)
                mapa.set_zoom(16)
        lista.bind("<<ListboxSelect>>", seleccionar)
        def marcar(i):
            lista.selection_clear(0, "end")
            lista.selection_set(i)
            lista.see(i)
            seleccionar(centrar=False)
        def abrir_grupo(grupo):
            indices = grupo["indices"]
            actual_idx = lista.curselection()
            pos = (indices.index(actual_idx[0]) + 1) % len(indices) if actual_idx and actual_idx[0] in indices else 0
            marcar(indices[pos])
            if len(indices) > 1:
                detalle.set(detalle.get() + f" · Registro {pos+1}/{len(indices)} en este punto; pulsa de nuevo para recorrerlos.")
        grupos = []

        def dibujar_plano(evento=None):
            plano.delete("all")
            w,h=plano.winfo_width(),plano.winfo_height()
            if w<120 or h<60:
                return
            if not limites:
                dibujar_mapa(plano)
                return
            sur,norte,oeste,este=limites
            for i in range(11):
                x=70+(w-94)*i/10
                plano.create_line(x,10,x,h-26,fill="#e1ebe6")
                if i%2==0:
                    plano.create_text(x,h-14,text=f"{oeste+(este-oeste)*i/10:.4f}°",font=("Arial",8),fill=GREEN)
            for i in range(7):
                y=10+(h-36)*i/6
                plano.create_line(70,y,w-24,y,fill="#e1ebe6")
                if i%2==0:
                    plano.create_text(63,y,text=f"{norte-(norte-sur)*i/6:.4f}°",anchor="e",font=("Arial",8),fill=GREEN)
            for j,grupo in enumerate(grupos):
                lat,lon=grupo["coords"]
                x=70+(lon-oeste)*(w-94)/(este-oeste)
                y=10+(norte-lat)*(h-36)/(norte-sur)
                n=len(grupo["indices"])
                capa_punto=seleccionados[grupo["indices"][0]]["capa"]
                color="#405b68" if n>1 else {"Sala":"#286c98","Alerta":"#cb6c1e","Capacitación":"#197553"}[capa_punto]
                radio=9 if n>1 else 6
                borde="#eda843" if coordenadas(actual())==grupo["coords"] else "white"
                plano.create_oval(x-radio,y-radio,x+radio,y+radio,fill=color,outline=borde,width=2,tags=f"grupo{j}")
                if n>1:
                    plano.create_text(x,y,text=n,fill="white",font=("Arial",8,"bold"),tags=f"grupo{j}")

        def pulsar_plano(evento):
            for tag in plano.gettags("current"):
                if tag.startswith("grupo"):
                    abrir_grupo(grupos[int(tag[5:])])
                    break

        if mapa is None:
            plano.bind("<Configure>",dibujar_plano)
            plano.bind("<Button-1>",pulsar_plano)
        def pintar():
            seleccionados[:] = [p for p in puntos if (zona.get()=="Todas las zonas" or p["zona"]==zona.get()) and (capa.get()=="Todas las capas" or p["capa"]==capa.get())]
            lista.delete(0, "end")
            detalle.set("")
            if mapa:
                mapa.delete_all_marker()
            ubicados = []
            grupos.clear()
            for i,p in enumerate(seleccionados):
                coords = coordenadas(p)
                lista.insert("end", f'{p["capa"]} · {p["zona"]} · {p["titulo"]}' + ("" if coords else " (sin ubicación)"))
                if not coords:
                    continue
                ubicados.append(coords)
                grupo = next((g for g in grupos if g["coords"] == coords), None)
                if grupo is None:
                    grupo = {"coords": coords, "indices": []}
                    grupos.append(grupo)
                grupo["indices"].append(i)
            if mapa:
                for grupo in grupos:
                    elementos = [seleccionados[i] for i in grupo["indices"]]
                    p = elementos[0]
                    if len(elementos)>1:
                        color = "#385d69"
                    elif p["capa"] == "Alerta":
                        color = {"Humo":"#d97706","Incendio reportado":"#b42318","Quema reportada":"#b58b14"}.get(p["titulo"],"#a65c12")
                    else:
                        color = {"Capacitación":"#28714e","Sala":"#286c98"}.get(p["capa"],"#385d69")
                    mapa.set_marker(*grupo["coords"], marker_color_circle=color,
                                    marker_color_outside=color, command=lambda _, g=grupo: abrir_grupo(g))
            posiciones.clear()
            posiciones.update({id(p):i for i,p in enumerate(seleccionados)})
            matriz[:], _ = matriz_geografica(seleccionados,limites=limites)
            celdas.clear()
            for f,fila in enumerate(matriz):
                for c,celda in enumerate(fila):
                    celdas.update({id(p):(f,c) for p in celda})
            mostrar_matriz()
            if mapa is None:
                dibujar_plano()
            estado.set(f"{len(ubicados)} registros ubicados   ·   {len(grupos)} ubicaciones   ·   {len(seleccionados)-len(ubicados)} sin coordenadas")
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
            elif p["capa"] == "Sala":
                self.editar_sala(p["codigo"])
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
        tablas = {"Mapa":"actividad", "Estadísticas":"inscripcion", "Agenda":"actividad", "Mi voluntariado":"inscripcion", "Dashboard":"actividad", "Gráficas ambientales":"actividad", "Inscripciones":"inscripcion", "Bitácora":"bitacora", "Capacitaciones": "actividad", "Solicitudes": "solicitud", "Voluntarios": "voluntario",
                  "Asistencia": "inscripcion", "Zonas y alertas": "alerta", "Reportes": "inscripcion",
                  "Mis inscripciones": "inscripcion", "Mi solicitud": "solicitud", "Salas": "sala"}
        if nombre not in self.modulos():
            return
        try:
            self.controlador.actualizar()
            if nombre not in self.modulos():
                self.mostrar_panel()
                return
            self.mostrar_panel(nombre)
            self.modelo.anotar_evento(self.controlador.cuenta_id, tablas[nombre], "CONSULTA",
                                      f"Consultó la sección {nombre}.")
        except pymysql.MySQLError as error:
            self.aviso(explicar_error_mysql(error))
        except ValueError as error:
            self.salir(mensaje=str(error))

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
        busqueda=None
        if filas:
            filtros=ttk.Frame(padre);filtros.pack(fill="x",pady=(4,0))
            busqueda=tk.StringVar()
            ttk.Label(filtros,text="Buscar").pack(side="left")
            ttk.Entry(filtros,textvariable=busqueda,width=30).pack(side="left",padx=6)
            ttk.Button(filtros,text="Limpiar",command=lambda:busqueda.set("")).pack(side="left")
            contador=tk.StringVar()
            ttk.Label(filtros,textvariable=contador).pack(side="right")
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
        tabla.tag_configure("alterna", background="#eef5f1")
        for n, (fila_id, valores, estado) in enumerate(filas):
            tabla.insert("", "end", iid=str(fila_id), values=valores, tags=(estado, "alterna") if n % 2 else (estado,))
        for estado, color in {"Activo": "#23704a", "Pendiente": "#81541c", "Inactivo": "#616970", "Confirmada":"#20613e", "Aprobada":"#20613e",
                              "Rechazada":"#972e35", "Verificada":"#20613e", "Inactiva":"#616970", "Activa":"#20613e",
                              "Próximamente": "#2b5d87", "Inscripciones abiertas": "#23704a",
                              "En curso": "#81541c", "Finalizada": "#616970", "Cancelada": "#a02a26"}.items():
            tabla.tag_configure(estado, foreground=color)
        if tabla.get_children():
            tabla.selection_set(tabla.get_children()[0])
        if busqueda is not None:
            def filtrar(*_):
                tabla.delete(*tabla.get_children())
                termino=busqueda.get().strip().casefold()
                encontrados=[(i,v,e) for i,v,e in filas if termino in " ".join(map(str,v)).casefold()]
                for n,(i,v,e) in enumerate(encontrados):
                    tabla.insert("","end",iid=str(i),values=v,tags=(e,"alterna") if n%2 else (e,))
                contador.set(f"{len(encontrados)} de {len(filas)} registros")
            busqueda.trace_add("write",filtrar)
            contador.set(f"{len(filas)} registros")
        return tabla

    def seleccionado(self, tabla):
        seleccion = tabla.selection()
        if not seleccion:
            self.aviso("Selecciona una fila.")
            return None
        return int(seleccion[0])

    def ver_voluntarios(self):
        pagina=self.pagina("Voluntarios")
        ttk.Label(pagina,text="Registro de voluntarios",style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina,text="Consulta y actualiza los perfiles de participación.",style="Subtitle.TLabel").pack(anchor="w",pady=(3,12))
        barra=ttk.Frame(pagina);barra.pack(fill="x",pady=(0,10))
        buscar=tk.StringVar();estado=tk.StringVar(value="Todos")
        ttk.Label(barra,text="Buscar").pack(side="left")
        ttk.Entry(barra,textvariable=buscar,width=25).pack(side="left",padx=6)
        ttk.Combobox(barra,textvariable=estado,values=("Todos","Activo","Inactivo"),state="readonly",width=12).pack(side="left")
        ttk.Button(barra,text="Limpiar",command=lambda:(buscar.set(""),estado.set("Todos"))).pack(side="left",padx=6)
        contador = tk.StringVar()
        ttk.Label(barra, textvariable=contador).pack(side="left", padx=5)
        columnas = [("Nombre completo", 225), ("Correo", 240), ("Disponibilidad", 155), ("Estado", 85)]
        tabla = self.tabla(pagina, columnas, [])

        def editar(evento=None):
            codigo = self.seleccionado(tabla)
            if codigo is not None:
                self.editar_voluntario(codigo)

        ttk.Button(barra, text="Editar perfil", command=editar).pack(side="right")
        tabla.bind("<Return>", editar)
        def cargar(*_):
            tabla.delete(*tabla.get_children())
            termino = buscar.get().strip().casefold()
            for codigo, perfil in self.controlador.datos["voluntarios"].items():
                if estado.get() not in ("Todos", perfil["estado"]):
                    continue
                if termino not in (perfil["nombre_completo"] + " " + perfil["correo"]).casefold():
                    continue
                tabla.insert("", "end", iid=str(codigo), tags=(perfil["estado"],),
                             values=(perfil["nombre_completo"], perfil["correo"],
                                     perfil.get("disponibilidad") or "Sin registrar", perfil["estado"]))
            contador.set(f"Perfiles: {len(tabla.get_children())}")

        buscar.trace_add("write", cargar)
        estado.trace_add("write", cargar)
        cargar()

    def catalogo_tarjetas(self,padre):
        interior,lienzo=self.area_desplazable(padre)
        tarjetas=[]
        def organizar(evento=None):
            ancho=lienzo.winfo_width()
            columnas=3 if ancho>=870 else 2 if ancho>=520 else 1
            for c in range(3): interior.columnconfigure(c,weight=int(c<columnas),uniform="catalogo" if c<columnas else "")
            for i,tarjeta in enumerate(tarjetas):
                tarjeta.grid(row=i//columnas,column=i%columnas,sticky="nsew",padx=(0,10),pady=(0,12))
        lienzo.bind("<Configure>",organizar,add="+")
        def mostrar(filas):
            for hijo in interior.winfo_children(): hijo.destroy()
            tarjetas.clear()
            for fila in filas:
                tarjetas.append(self.tarjeta_catalogo(interior,*fila))
            if not tarjetas:
                tk.Label(interior,text="No hay registros para estos filtros.",bg="#f3f7f4",
                         fg="#527266",font=("Arial",12)).grid(row=0,column=0,sticky="w",pady=20)
            organizar()
            lienzo.yview_moveto(0)
        return mostrar

    def tarjeta_catalogo(self,padre,titulo,zona,estado,detalles,acciones,indice=0,icono="hoja"):
        paleta=[("#b9ddc8","#6baf90"),("#efd9aa","#bd985a"),("#c1dfed","#80acc6"),("#d8cbe9","#a393bc")]
        color,tinta=paleta[indice%len(paleta)]
        caja,interior=self.tarjeta_redonda(padre,"white","#b8cec1")
        cab=tk.Canvas(interior,height=82,width=1,bg=color,highlightthickness=0)
        cab.pack(fill="x")
        def dibujar(evento=None):
            self.icono_tarjeta(cab,icono,tinta)
            cab.delete("zona")
            ancho=max(70,cab.winfo_width()-105)
            cab.create_text(12,12,text=str(zona),width=ancho,fill="#214a3b",font=("Arial",10,"bold"),anchor="nw",tags="zona")
        cab.bind("<Configure>",dibujar)
        cuerpo=tk.Frame(interior,bg="white");cuerpo.pack(fill="both",expand=True,padx=4,pady=(12,3))
        lbl=tk.Label(cuerpo,text=titulo,bg="white",fg="#173e31",font=("Arial",13,"bold"),
                     anchor="w",justify="left",wraplength=220)
        lbl.pack(fill="x",pady=(0,8))
        etiquetas=[lbl]
        for texto in detalles:
            l=tk.Label(cuerpo,text=texto,bg="white",fg="#516c60",font=("Arial",10),anchor="w",justify="left",wraplength=220)
            l.pack(fill="x",pady=2);etiquetas.append(l)
        def ajustar(evento):
            ancho=max(80,evento.width-2)
            for l in etiquetas:
                if int(l.cget("wraplength"))!=ancho: l.configure(wraplength=ancho)
        cuerpo.bind("<Configure>",ajustar)
        tk.Frame(cuerpo,bg="#dce9e1",height=1).pack(fill="x",pady=(9,7))
        color_estado = "#dcefe3" if estado in ("Activo","Activa","Aprobada","Confirmada","Inscripciones abiertas") else "#f3e5c8" if estado in ("Pendiente","Próximamente","En curso") else "#e8eeeb" if estado in ("Finalizada","Inactivo") else "#f3dddd" if estado in ("Rechazada","Cancelada") else "#e5ece7"
        tk.Label(cuerpo,text=estado,bg=color_estado,fg="#244e3e",font=("Arial",9,"bold"),
                 padx=8,pady=5,wraplength=180,justify="left").pack(anchor="w",pady=(0,8))
        for j,(texto,accion) in enumerate(acciones):
            ttk.Button(cuerpo,text=texto,command=accion,style="Primary.TButton" if j==0 else "TButton").pack(fill="x",pady=(0,4))
        return caja

    def ver_actividades(self, personales=False):
        pagina=self.pagina("Capacitaciones")
        gestion=self.gestiona_jornadas()
        voluntario=self.controlador.rol=="Voluntario"
        titulo="Mis inscripciones" if personales else "Gestión de capacitaciones" if gestion else "Capacitaciones disponibles"
        ttk.Label(pagina,text=titulo,style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina,text="Explora las capacitaciones, fechas y espacios de formación.",style="Subtitle.TLabel").pack(anchor="w",pady=(3,12))
        datos=self.controlador.datos
        zona=tk.StringVar(value="Todas")
        buscar=tk.StringVar()
        estado=tk.StringVar(value="Todos")
        solo_con_cupo=tk.BooleanVar(value=False)
        barra=ttk.Frame(pagina);barra.pack(fill="x",pady=(0,6))
        ttk.Label(barra,text="Zona").pack(side="left",padx=(0,4))
        ttk.Combobox(barra,textvariable=zona,values=("Todas",*sorted(datos["zonas"].values())),state="readonly",width=17).pack(side="left",padx=(0,8))
        if gestion:
            ttk.Label(barra,text="Estado").pack(side="left")
            ttk.Combobox(barra,textvariable=estado,values=("Todos",*ACTIVITY_STATES),state="readonly",width=17).pack(side="left",padx=4)
            ttk.Button(barra,text="+ Nueva capacitación",style="Primary.TButton",command=self.editar_actividad).pack(side="right")
        elif voluntario and not personales:
            ttk.Checkbutton(barra,text="Solo con cupos abiertos",variable=solo_con_cupo).pack(side="left")
        elif personales:
            ttk.Button(barra,text="Ver capacitaciones",command=lambda:self.consultar_pestana("Capacitaciones")).pack(side="right")
        else:
            solicitudes=datos["solicitudes"]
            disponible=not solicitudes or solicitudes[0]["estado"]=="Rechazada"
            ttk.Button(barra,text="Solicitar voluntariado" if disponible else "Mi solicitud",style="Primary.TButton",
                       command=self.solicitar_ingreso if disponible else lambda:self.consultar_pestana("Mi solicitud")).pack(side="right")
        filtros=ttk.Frame(pagina);filtros.pack(fill="x",pady=(0,10))
        ttk.Label(filtros,text="Buscar").pack(side="left")
        ttk.Entry(filtros,textvariable=buscar,width=27).pack(side="left",padx=6)
        ttk.Button(filtros,text="Limpiar",command=lambda:(buscar.set(""),zona.set("Todas"),estado.set("Todos"),solo_con_cupo.set(False))).pack(side="left")
        contador=tk.StringVar();ttk.Label(filtros,textvariable=contador).pack(side="right")
        mostrar=self.catalogo_tarjetas(pagina)
        registros={r["id_actividad"]:r for r in datos["registros"]}
        def detalle(i):
            a=datos["actividades"][i]
            if not gestion and not voluntario:
                self.ver_detalle(a["nombre"],f"Zona: {a['zona']}\nLugar: {a['lugar']}\nFecha: {a['fecha']}\nCupos disponibles: {max(0,a['cupo']-a['inscritos'])}\nEstado: {a['estado']}\n\nPara inscribirte, primero solicita tu incorporación como voluntario.")
            else:
                self.ver_detalle(a["nombre"],f"Zona: {a['zona']}\nLugar: {a['lugar']}\nFecha: {a['fecha']}\nCupos: {a['cupo']}\nInscritos: {a['inscritos']}\nEstado: {a['estado']}")
        def inscribir(i,cancelar=False):
            if self.controlador.rol!="Voluntario":return
            self.operar(lambda:self.modelo.cambiar_inscripcion(i,self.controlador.usuario,cancelar),
                        "Inscripción cancelada." if cancelar else "Inscripción registrada.")
        def cargar(*_):
            filas=[]
            ahora=datetime.now().strftime("%Y-%m-%d %H:%M")
            for i,a in datos["actividades"].items():
                if zona.get()!="Todas" and a["zona"]!=zona.get():continue
                if estado.get()!="Todos" and a["estado"]!=estado.get():continue
                if buscar.get().strip().casefold() not in " ".join(str(a.get(k,"")) for k in ("nombre","zona","lugar","estado","fecha")).casefold():continue
                if personales and i not in registros:continue
                if not gestion and not personales and (a["estado"] not in ACTIVITY_STATES[:2] or str(a["fecha"])[:16]<=ahora):continue
                cupos=max(0,a["cupo"]-a["inscritos"])
                abierta=a["estado"]=="Inscripciones abiertas" and cupos>0 and str(a["fecha"])[:16]>ahora
                if solo_con_cupo.get() and not abierta:continue
                detalles=[str(a["fecha"])[:16],a["lugar"]]
                situacion=a["estado"]
                acciones=[]
                if gestion:
                    detalles.append(f"{a['inscritos']} inscritos · {a['cupo']} cupos")
                    acciones=[("Editar",lambda i=i:self.editar_actividad(i)),
                              ("Registrar asistencia",lambda i=i:self.mostrar_panel("Asistencia",actividad=i))]
                elif personales:
                    r=registros[i];situacion=r["estado"]
                    detalles.append("Asistencia: "+(r["asistencia"] if situacion!="Cancelada" else "—"))
                    if situacion!="Cancelada" and a["estado"] in ACTIVITY_STATES[:2] and str(a["fecha"])[:16]>ahora:
                        acciones.append(("Cancelar inscripción",lambda i=i:inscribir(i,True)))
                else:
                    detalles.append(f"{cupos} cupos disponibles")
                    if voluntario and abierta and (i not in registros or registros[i]["estado"]=="Cancelada"):
                        acciones.append(("Inscribirme",lambda i=i:inscribir(i)))
                acciones.append(("Ver detalle  →",lambda i=i:detalle(i)))
                filas.append((a["nombre"],a["zona"],situacion,detalles,acciones,len(filas),"hoja" if len(filas)%3==0 else "libro" if len(filas)%3==1 else "calendario"))
            contador.set(f"{len(filas)} capacitaciones")
            mostrar(filas)
        for v in (zona,buscar,estado,solo_con_cupo):v.trace_add("write",cargar)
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

    def ver_salas(self):
        if not self.gestiona_jornadas():return
        pagina=self.pagina("Salas")
        ttk.Label(pagina,text="Salas y espacios de capacitación",style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina,text="Capacidad, disponibilidad y ubicación por zona.",style="Subtitle.TLabel").pack(anchor="w",pady=(3,10))
        salas=self.controlador.datos.get("salas",{})
        tarjetas=tk.Frame(pagina,bg="#f3f7f4");tarjetas.pack(fill="x",pady=(0,10))
        barra=ttk.Frame(pagina);barra.pack(fill="x",pady=(0,10))
        zona=tk.StringVar(value="Todas las zonas")
        buscar=tk.StringVar()
        ttk.Combobox(barra,textvariable=zona,values=("Todas las zonas",*sorted({r["zona"] for r in salas.values()})),state="readonly",width=19).pack(side="left")
        ttk.Entry(barra,textvariable=buscar,width=20).pack(side="left",padx=6)
        ttk.Button(barra,text="Limpiar",command=lambda:(zona.set("Todas las zonas"),buscar.set(""))).pack(side="left")
        ttk.Button(barra,text="+ Nueva sala",style="Primary.TButton",command=self.editar_sala).pack(side="right")
        mostrar=self.catalogo_tarjetas(pagina)
        def abrir_mapa(i):
            r=salas[i]
            if r["latitud"] is None or r["longitud"] is None:
                self.aviso("Registra las coordenadas de la sala antes de abrir el mapa.");return
            webbrowser.open("https://www.google.com/maps/search/?"+urlencode({"api":1,"query":f"{r['latitud']},{r['longitud']}"}))
        def cargar(*_):
            filtradas=[(i,r) for i,r in salas.items() if zona.get() in ("Todas las zonas",r["zona"]) and buscar.get().casefold() in (r["nombre"]+" "+r["zona"]+" "+(r["direccion"] or "")).casefold()]
            for hijo in tarjetas.winfo_children():hijo.destroy()
            self.tarjetas_indicadores(tarjetas,[("Espacios registrados",len(filtradas)),("Salas activas",sum(bool(r["activo"]) for i,r in filtradas)),("Plazas activas",sum(r["capacidad"] for i,r in filtradas if r["activo"]))])
            mostrar([(r["nombre"],r["zona"],"Activo" if r["activo"] else "Inactivo",
                      [f"{r['capacidad']} plazas",r["direccion"] or "Dirección sin registrar"],
                      [("Editar sala",lambda i=i:self.editar_sala(i)),("Google Maps",lambda i=i:abrir_mapa(i))],j,"calendario") for j,(i,r) in enumerate(filtradas)])
        zona.trace_add("write",cargar);buscar.trace_add("write",cargar)
        cargar()


    def editar_sala(self,codigo=None):
        if not self.gestiona_jornadas(): return
        anterior=self.controlador.datos.get("salas",{}).get(codigo)
        zonas=tuple(f"{i} · {z}" for i,z in self.controlador.datos["zonas"].items())
        if not zonas and anterior is None:
            self.aviso("Registra primero una zona.");return
        campos=[("nombre","Nombre de la sala",())]
        if anterior is None: campos.append(("zona","Zona",zonas))
        campos.extend([("cupo","Capacidad máxima",()),("direccion","Dirección (opcional)",()),("estado","Disponibilidad",VOLUNTEER_STATES),("latitud","Latitud (opcional)",()),("longitud","Longitud (opcional)",())])
        datos=dict(anterior or {},cupo=anterior['capacidad'] if anterior else 25,estado="Activo" if not anterior or anterior['activo'] else "Inactivo")
        self.formulario("Editar sala" if anterior else "Registrar sala",campos,datos,lambda v:self.operar(lambda:self.modelo.guardar_sala(codigo,v),"Sala guardada."))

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
        zonas = ["Todas las zonas", *self.controlador.datos["zonas"].values()]
        estados = ["Todos los estados", *ACTIVITY_STATES]
        zona = tk.StringVar(value=zonas[0])
        estado = tk.StringVar(value=estados[0])
        ttk.Label(barra, text="Zona").pack(side="left")
        ttk.Combobox(barra, textvariable=zona, values=zonas, state="readonly", width=22).pack(side="left", padx=5)
        ttk.Label(barra, text="Estado de la capacitación").pack(side="left")
        ttk.Combobox(barra, textvariable=estado, values=estados, state="readonly", width=23).pack(side="left", padx=5)
        fechas = ttk.Frame(pagina)
        fechas.pack(fill="x", pady=(5, 0))
        ttk.Label(fechas, text="Desde (AAAA-MM-DD)").pack(side="left")
        desde = ttk.Entry(fechas, width=12)
        desde.pack(side="left", padx=5)
        ttk.Label(fechas, text="Hasta (AAAA-MM-DD)").pack(side="left")
        hasta = ttk.Entry(fechas, width=12)
        hasta.pack(side="left", padx=5)
        resultado = tk.StringVar()
        ttk.Label(pagina, textvariable=resultado).pack(anchor="w", pady=(5, 0))
        campos = [("Actividad", 185), ("Zona", 115), ("Fecha", 135), ("Estado", 130),
                  ("Cupo", 50), ("Confirmadas", 90), ("Asistieron", 75), ("% asistencia", 95)]
        tabla = self.tabla(pagina, campos, [])

        def filtrar():
            try:
                filas = filas_reporte_participacion(
                    self.controlador.datos, zona.get() if zona.get() != zonas[0] else "",
                    estado.get() if estado.get() != estados[0] else "",
                    desde.get().strip(), hasta.get().strip())
            except ValueError as exc:
                self.aviso(str(exc))
                return False
            tabla.delete(*tabla.get_children())
            for fila in filas:
                tabla.insert("", "end", values=fila)
            resultado.set(f"Capacitaciones encontradas: {len(filas)}")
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
        ttk.Button(fechas,text="Filtrar",command=filtrar).pack(side="left",padx=5)
        ttk.Button(fechas,text="Exportar CSV",command=exportar).pack(side="right")
        filtrar()

    def ver_inscripciones_gestion(self):
        if not self.gestiona_jornadas():
            return
        pagina=self.pagina("Inscripciones")
        ttk.Label(pagina,text="Inscripciones y asignaciones",style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina,text="Selecciona una capacitación abierta y un voluntario habilitado.",style="Subtitle.TLabel").pack(anchor="w",pady=(2,10))
        datos=self.controlador.datos
        actividades=datos["actividades"]
        try:
            participantes=self.modelo.participantes_habilitados()
        except (ValueError,pymysql.MySQLError) as exc:
            self.aviso(explicar_error_mysql(exc) if isinstance(exc,pymysql.MySQLError) else str(exc))
            return
        opciones={f'{a["id_actividad"]} · {a["nombre"]} · {str(a["fecha"])[:16]}':a for a in actividades.values()}
        personas={f'{p["id_voluntario"]} · {p["nombre"]}':p["id_voluntario"] for p in participantes}
        panel=ttk.Frame(pagina,style="Card.TFrame",padding=12);panel.pack(fill="x")
        act=tk.StringVar(value=next((k for k,a in opciones.items() if a["estado"]=="Inscripciones abiertas"),next(iter(opciones),"")))
        vol=tk.StringVar(value=next(iter(personas),""))
        for etiqueta,var,values in (("Capacitación",act,opciones),("Voluntario activo",vol,personas)):
            ttk.Label(panel,text=etiqueta,style="Card.TLabel").pack(anchor="w")
            ttk.Combobox(panel,textvariable=var,values=tuple(values),state="readonly").pack(fill="x",pady=(2,7))
        informacion=tk.StringVar()
        ttk.Label(panel,textvariable=informacion,style="Card.TLabel").pack(anchor="w",pady=2)
        barra=ttk.Frame(pagina);barra.pack(fill="x",pady=(8,0))
        buscar=tk.StringVar()
        ttk.Label(barra,text="Buscar participante").pack(side="left")
        ttk.Entry(barra,textvariable=buscar,width=24).pack(side="left",padx=5)
        tabla=self.tabla(pagina,[("Participante",190),("Estado",115),("Asistencia",115)],[])
        por_id={}
        def cargar(*_):
            tabla.delete(*tabla.get_children());por_id.clear()
            a=opciones.get(act.get())
            if not a:
                informacion.set("No hay capacitaciones registradas.");return
            informacion.set(f'{a["estado"]} · {a["inscritos"]}/{a["cupo"]} cupos ocupados')
            for r in datos["registros"]:
                nombre=r["nombre"]+" "+r["apellido"]
                if r["id_actividad"]==a["id_actividad"] and buscar.get().casefold() in nombre.casefold():
                    por_id[r["id_inscripcion"]]=r
                    tabla.insert("","end",iid=str(r["id_inscripcion"]),values=(nombre,r["estado"],r["asistencia"]),tags=(r["estado"],))
        def asignar():
            a=opciones.get(act.get()); v=personas.get(vol.get())
            if not a or v is None: self.aviso("Selecciona la capacitación y el voluntario.");return
            self.operar(lambda:self.modelo.cambiar_inscripcion(a["id_actividad"],v,False,gestion=True),"Inscripción confirmada.")
        def cancelar():
            codigo=self.seleccionado(tabla)
            if codigo is None or codigo not in por_id:return
            r=por_id[codigo]
            self.operar(lambda:self.modelo.cambiar_inscripcion(r["id_actividad"],r["id_voluntario"],True,gestion=True),"Inscripción cancelada.")
        ttk.Button(panel,text="Confirmar asignación",style="Primary.TButton",command=asignar).pack(anchor="e",pady=3)
        ttk.Button(barra,text="Limpiar",command=lambda:buscar.set("")).pack(side="left")
        ttk.Button(barra,text="Cancelar seleccionada",command=cancelar).pack(side="right")
        act.trace_add("write",cargar);buscar.trace_add("write",cargar)
        cargar()

    def ver_asistencia(self, actividad=None):
        if not self.gestiona_jornadas(): return
        pagina=self.pagina("Asistencia")
        ttk.Label(pagina,text="Registro de asistencia",style="Title.TLabel").pack(anchor="w")
        ttk.Label(pagina,text="Filtra por capacitación y selecciona un participante confirmado.",style="Subtitle.TLabel").pack(anchor="w",pady=(3,10))
        datos=self.controlador.datos
        opciones={"Todas las capacitaciones":None}
        opciones.update({f'{a["id_actividad"]} · {a["nombre"]} · {str(a["fecha"])[:16]}':a["id_actividad"] for a in datos["actividades"].values()})
        seleccion=tk.StringVar(value=next((k for k,i in opciones.items() if i==actividad),"Todas las capacitaciones"))
        barra=ttk.Frame(pagina);barra.pack(fill="x")
        ttk.Combobox(barra,textvariable=seleccion,values=tuple(opciones),state="readonly").pack(fill="x",pady=(0,6))
        busqueda=tk.StringVar()
        fila=ttk.Frame(pagina);fila.pack(fill="x",pady=(0,6))
        ttk.Label(fila,text="Buscar voluntario").pack(side="left")
        ttk.Entry(fila,textvariable=busqueda,width=24).pack(side="left",padx=5)
        ttk.Button(fila,text="Limpiar",command=lambda:busqueda.set("")).pack(side="left")
        contador=tk.StringVar()
        ttk.Label(fila,textvariable=contador).pack(side="right")
        botones=ttk.Frame(pagina);botones.pack(fill="x",pady=5)
        tabla=self.tabla(pagina,[("Capacitación",240),("Voluntario",170),("Inscripción",100),("Asistencia",115)],[])
        def cargar(*_):
            tabla.delete(*tabla.get_children())
            id_act=opciones.get(seleccion.get())
            total=0
            for r in datos["registros"]:
                nombre=r["nombre"]+" "+r["apellido"]
                if r["estado"]!="Confirmada" or (id_act is not None and r["id_actividad"]!=id_act) or busqueda.get().casefold() not in nombre.casefold():
                    continue
                tabla.insert("","end",iid=str(r["id_inscripcion"]),values=(r["actividad"],nombre,r["estado"],r["asistencia"]),tags=("alterna",) if total%2 else ())
                total+=1
            contador.set(f"{total} inscripciones confirmadas")
        def marcar(valor):
            codigo=self.seleccionado(tabla)
            if codigo is not None:
                self.operar(lambda:self.modelo.registrar_asistencia(codigo,valor),"Asistencia guardada.")
        for valor in ("Asistió","No asistió","Justificado"):
            ttk.Button(botones,text=valor,command=lambda v=valor:marcar(v)).pack(side="left",padx=(0,5))
        seleccion.trace_add("write",cargar);busqueda.trace_add("write",cargar)
        cargar()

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
        lienzo.configure(yscrollcommand=barra.set, yscrollincrement=24)
        lienzo._voltria_scroll = True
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
            if clave=="correo" and (datos.get("correo") or "").endswith(DOMINIO_VOLTRIA) and titulo in ("Mi perfil","Voluntario"):
                control.configure(state="readonly")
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
                return self.operar(lambda: self.modelo.guardar_perfil_usuario(self.controlador.cuenta_id, valores), "Perfil actualizado.")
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
        if not self.gestiona_jornadas(): return
        anterior=self.controlador.datos["actividades"].get(codigo)
        salas={i:f"{i} · {r['nombre']} / {r['zona']} ({r['capacidad']} plazas)" for i,r in self.controlador.datos.get("salas",{}).items() if (r['activo'] and r['id_zona'] in self.controlador.datos['zonas']) or (anterior and anterior.get('id_sala')==i)}
        if not salas:
            self.aviso("Registra una sala activa antes de programar una capacitación.");return
        alertas={i:f"{i} · {a['zona']} · {a['referencia']}" for i,a in self.controlador.datos["alertas"].items()}
        campos=[("nombre","Actividad",()),("sala","Sala / zona / capacidad",tuple(salas.values())),
                ("alerta","Alerta relacionada (misma zona)",("Ninguna",*alertas.values())),
                ("fecha","Fecha y hora (AAAA-MM-DD HH:MM)",()),("cupo","Cupo",()),("estado","Estado",ACTIVITY_STATES),
                ("latitud","Latitud del encuentro (opcional)",()),("longitud","Longitud del encuentro (opcional)",())]
        def guardar(valores):
            return self.operar(lambda:self.modelo.guardar_actividad_sql(codigo,valores,anterior),"Actividad guardada.")
        datos={"cupo":min(25,self.controlador.datos['salas'][next(iter(salas))]['capacidad']),"fecha":datetime.now().strftime("%Y-%m-%d %H:%M")}
        if anterior:
            if anterior['id_sala'] not in salas:
                self.aviso("La sala anterior no está disponible. Actualiza los datos.");return
            datos=dict(anterior,fecha=str(anterior["fecha"]),sala=salas.get(anterior['id_sala'],next(iter(salas.values()))),alerta=alertas.get(anterior['id_alerta'],"Ninguna"))
        self.formulario("Editar capacitación" if anterior else "Nueva capacitación",campos,datos,guardar)


if __name__ == "__main__":
    Voltria().mainloop()
