#!/usr/bin/env python3
"""Genera club-365-2027.ics (fuente única de los eventos 2027).
Uso (desde la carpeta calendario/):  python3 generar-ics.py
Para agregar o cambiar un evento, edita la lista EVENTOS y vuelve a correrlo; luego commit + push.
La página (index.html) lee el .ics, así que no hay que tocar nada más.
"""
from datetime import date, datetime, timedelta
import calendar

TODOS = ['club2', 'club3', 'club4', 'membresia']
NOMBRE = {'club2': 'Club 2', 'club3': 'Club 3', 'club4': 'Club 4', 'membresia': 'Membresía'}
EVENTOS = []  # (uid, titulo, inicio, fin_incluido, hora_ini, hora_fin, clubes, descripcion)


def aplica(clubes):
    return 'todos los clubes y Membresía' if set(clubes) == set(TODOS) else ', '.join(NOMBRE[c] for c in clubes)


def add(uid, titulo, ini, fin=None, h=None, clubes=TODOS, desc=''):
    EVENTOS.append((uid, titulo, ini, fin or ini, h, clubes, desc))


# Citas financieras: último domingo de cada mes
for m in range(1, 13):
    d = date(2027, m, calendar.monthrange(2027, m)[1])
    while d.weekday() != 6:
        d -= timedelta(days=1)
    add(f'cita-2027-{m:02d}', 'Cita financiera · Club 365', d, clubes=TODOS,
        desc='Cita financiera virtual con Andre y Tina (último domingo del mes, en la mañana). La hora exacta y el enlace se confirman en el grupo de WhatsApp.')

# Sesiones VIP: día 28 de cada mes (fin de semana -> día hábil más cercano), 5 a 6 pm
for m in range(1, 13):
    d = date(2027, m, 28)
    if d.weekday() == 5: d -= timedelta(days=1)      # sábado -> viernes
    elif d.weekday() == 6: d += timedelta(days=1)    # domingo -> lunes
    add(f'vip-2027-{m:02d}', 'Sesión VIP con Andrea y Tina · Club 365', d, h=('170000', '180000'), clubes=TODOS,
        desc='Sesión VIP virtual con Andrea y Tina, de 5:00 a 6:00 pm (hora Colombia). Cupo máximo: 20 personas. Cuenta para el 70% de asistencia. El enlace se comparte en el grupo de WhatsApp.')

D = date
# Enero y febrero 2027 (Sofi, 23 dic 2026): agenda de asesorías 1:1 del 25 al 29 de enero
add('agenda-asesorias-2027-01', 'Abre la agenda de asesorías 1:1 · Club 2 y Club 3', D(2027, 1, 25), clubes=['club2', 'club3'],
    desc='Hoy abre la agenda para reservar tu asesoría 1:1 de enero. Las asesorías son del 25 al 29 de enero. Aplica a: Club 2 y Club 3.')
add('asesorias-2027-01', 'Asesorías 1:1 · Club 2 y Club 3', D(2027, 1, 25), D(2027, 1, 29), clubes=['club2', 'club3'],
    desc='Del 25 al 29 de enero: reserva tu cupo en la agenda. Aplica a: Club 2 y Club 3.')
add('presentacion-2027-01-28', 'Presentación y contexto del Club 365', D(2027, 1, 28), h=('183000', '193000'), clubes=['club2', 'club3', 'membresia'],
    desc='Reunión de presentación y contexto del Club 365, a las 6:30 pm (hora Colombia). ¡Te esperamos! El enlace se comparte en el grupo de WhatsApp.')
add('cierre-mes-2027-01-30', 'Cierre de mes de enero juntas', D(2027, 1, 30), h=('103000', '120000'), clubes=['club2', 'club3', 'membresia'],
    desc='Cierre de mes de enero juntas, sábado a las 10:30 am (hora Colombia). El enlace se comparte en el grupo de WhatsApp.')
add('curso-creciendo-juntas-2027-02-01', 'Inicia el curso Creciendo juntas', D(2027, 2, 1), h=('070000', '080000'), clubes=['club2', 'club3', 'membresia'],
    desc='Iniciamos con el curso de Creciendo juntas, a las 7:00 am (hora Colombia), para organizar tus finanzas personales.')
add('vision-board-2027-02-06', 'Creamos tu vision board con los clubes', D(2027, 2, 6), h=('100000', '120000'), clubes=['club2', 'club3', 'membresia'],
    desc='Creamos tu vision board con los clubes, sábado a las 10:00 am (hora Colombia). El enlace se comparte en el grupo de WhatsApp.')
add('cursos-finanzas-inversiones-2027-02-01', 'Se abren los cursos de finanzas e inversiones · Club 3', D(2027, 2, 1), clubes=['club3'],
    desc='Desde hoy tienes acceso a los cursos de finanzas e inversiones. Aplica a: Club 3.')
add('sesion-dudas-2027-02-25', 'Sesión de dudas de los cursos · Club 3', D(2027, 2, 25), h=('183000', '193000'), clubes=['club3'],
    desc='Sesión de dudas de los cursos de finanzas e inversiones, a las 6:30 pm (hora Colombia). El enlace se comparte en el grupo de WhatsApp. Aplica a: Club 3.')
add('curso-portafolio-2027-02-15', 'Abre tu curso de portafolio 💼', D(2027, 2, 15), clubes=['club2'],
    desc='Hoy empieza el curso de portafolio del Club 2: ya tienes acceso en la plataforma. Aplica a: Club 2.')
add('cierre-mes-2027-02-27', 'Cierre de mes de febrero juntas', D(2027, 2, 27), h=('103000', '120000'), clubes=['club2', 'club3'],
    desc='Cierre de mes de febrero juntas, sábado a las 10:30 am (hora Colombia). El enlace se comparte en el grupo de WhatsApp. Aplica a: Club 2 y Club 3.')
# Resto del año: las dos primeras semanas del mes
for uid, titulo, mes, clubes in [
    ('asesorias-2027-04-club3', 'Club 3', 4, ['club3']),
    ('asesorias-2027-05-club2', 'Club 2', 5, ['club2']),
    ('asesorias-2027-06-club3', 'Club 3', 6, ['club3']),
    ('asesorias-2027-08-club4-membresia', 'Club 4 y Membresía', 8, ['club4', 'membresia']),
    ('asesorias-2027-10-club4-membresia', 'Club 4 y Membresía', 10, ['club4', 'membresia']),
    ('asesorias-2027-12-club4', 'Club 4', 12, ['club4']),
]:
    add(uid, f'Ventana de asesorías 1:1 · {titulo}', D(2027, mes, 1), D(2027, mes, 14), clubes=clubes,
        desc=f'Dos primeras semanas del mes para tu asesoría 1:1. Reserva tu cupo en la agenda. Aplica a: {aplica(clubes)}.')

add('festival-2027-03-13', 'Festival Feminario Bogotá · Club 2, Club 3 y Membresía', D(2027, 3, 13),
    clubes=['club2', 'club3', 'membresia'],
    desc='Festival Feminario en Bogotá y lanzamiento público de la app (Encuentro 2). La hora y el lugar se confirman por correo y WhatsApp. Aplica a: Club 2, Club 3 y Membresía.')
add('graduacion-2027-club2', 'Graduación Club 2', D(2027, 7, 25), clubes=['club2'],
    desc='Graduación del Club 2 (domingo). La hora y el lugar se confirman por correo y WhatsApp. Aplica a: Club 2.')
add('graduacion-2027-club3', 'Graduación Club 3', D(2027, 12, 19), clubes=['club3'],
    desc='Graduación del Club 3 (domingo). La hora y el lugar se confirman por correo y WhatsApp. Aplica a: Club 3.')


def esc(t):
    return t.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')


def plegar(linea):
    """RFC 5545: líneas de máx. 75 octetos, continuación con espacio."""
    b = linea.encode('utf-8'); out = []
    while len(b) > 75:
        corte = 75
        while (b[corte] & 0xC0) == 0x80: corte -= 1
        out.append(b[:corte].decode('utf-8')); b = b' ' + b[corte:]
    out.append(b.decode('utf-8'))
    return '\r\n'.join(out)



IDX = {'club3': dict(archivo='club-365-2027.ics', nombre='Club 365 · Feminario', excluir=('cita-2027-01', 'cita-2027-02', 'vip-2027-01', 'curso-creciendo-juntas-2027-02-01', 'agenda-asesorias-2027-01')),
       'club2': dict(archivo='club-2-2027.ics', nombre='Club 2 · Feminario',
                     excluir=('cita-2027-01', 'cita-2027-02', 'vip-2027-01', 'agenda-asesorias-2027-01', 'asesorias-2027-01', 'presentacion-2027-01-28', 'curso-creciendo-juntas-2027-02-01'))}
TODOS_EV = list(EVENTOS)
for club, cfg in IDX.items():
    # Por ahora solo se publican enero y febrero 2027 (el resto queda en EVENTOS para cuando se active)
    ev = [e for e in TODOS_EV if date(2027, 1, 1) <= e[2] <= date(2027, 2, 28) and club in e[5] and e[0] not in cfg['excluir']]
    ev = [(u, t.replace('con los clubes', 'con el ' + NOMBRE[club]).replace(' · Club 2 y Club 3', f' · {NOMBRE[club]}'), i, f, h, [club], d.replace('con los clubes', 'con el ' + NOMBRE[club]).replace('Club 2 y Club 3', NOMBRE[club]).replace('Club 2, Club 3 y Membresía', NOMBRE[club])) for u, t, i, f, h, c, d in ev]
    L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Feminario//Club 365 2027//ES', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
         'X-WR-CALNAME:' + cfg['nombre'], 'X-WR-CALDESC:Eventos de ' + NOMBRE[club] + ' 2027 de Feminario. Se actualiza solo.',
         'X-WR-TIMEZONE:America/Bogota', 'REFRESH-INTERVAL;VALUE=DURATION:PT12H', 'X-PUBLISHED-TTL:PT12H',
         'BEGIN:VTIMEZONE', 'TZID:America/Bogota', 'BEGIN:STANDARD', 'DTSTART:19700101T000000',
         'TZOFFSETFROM:-0500', 'TZOFFSETTO:-0500', 'TZNAME:-05', 'END:STANDARD', 'END:VTIMEZONE']
    for uid, titulo, ini, fin, h, clubes, desc in sorted(ev, key=lambda e: (e[2], e[3], e[0])):
        L += ['BEGIN:VEVENT', f'UID:{uid}@feminario.co', 'DTSTAMP:20261221T000000Z']
        if h:
            L += [f'DTSTART;TZID=America/Bogota:{ini:%Y%m%d}T{h[0]}', f'DTEND;TZID=America/Bogota:{fin:%Y%m%d}T{h[1]}']
        else:
            L += [f'DTSTART;VALUE=DATE:{ini:%Y%m%d}', f'DTEND;VALUE=DATE:{(fin + timedelta(days=1)):%Y%m%d}']
        L += [f'SUMMARY:{esc(titulo)}', f'DESCRIPTION:{esc(desc)}', 'CATEGORIES:' + ','.join(NOMBRE[c] for c in clubes),
              'X-CLUBES:' + ','.join(clubes), 'END:VEVENT']
    L.append('END:VCALENDAR')
    with open(cfg['archivo'], 'w', encoding='utf-8', newline='') as f:
        f.write('\r\n'.join(plegar(x) for x in L) + '\r\n')
    print(club, len(ev), 'eventos')
