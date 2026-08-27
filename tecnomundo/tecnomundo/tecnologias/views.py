from django.shortcuts import render, get_object_or_404

# Info dinámica: lista de tecnologías que cambiaron el mundo
TECNOLOGIAS = [
    {
        "id": 1,
        "slug": "imprenta",
        "nombre": "La Imprenta",
        "anio": "1440",
        "inventor": "Johannes Gutenberg",
        "resumen": "Permitió la reproducción masiva de textos y democratizó el acceso al conocimiento.",
        "descripcion": (
            "La imprenta de tipos móviles revolucionó la manera en que la información se "
            "difundía en la sociedad. Antes de su invención, los libros se copiaban a mano, "
            "un proceso lento y costoso reservado a unos pocos. Gutenberg combinó tipos móviles "
            "reutilizables, tinta a base de aceite y una prensa adaptada de las prensas de vino "
            "para crear un sistema capaz de producir miles de copias idénticas. Esto aceleró la "
            "alfabetización, impulsó la Reforma Protestante y sentó las bases de la ciencia moderna "
            "al permitir que el conocimiento circulara rápidamente entre investigadores."
        ),
        "icono": "🖨️",
    },
    {
        "id": 2,
        "slug": "electricidad",
        "nombre": "La Electricidad",
        "anio": "1879",
        "inventor": "Thomas Edison / Nikola Tesla",
        "resumen": "Transformó la industria, el hogar y la vida cotidiana con energía accesible.",
        "descripcion": (
            "La domesticación de la electricidad, con hitos como la lámpara incandescente de Edison "
            "y el sistema de corriente alterna de Tesla, cambió por completo la forma de vivir y "
            "trabajar. Permitió la iluminación nocturna de ciudades, la automatización de fábricas "
            "y, más tarde, el funcionamiento de prácticamente todos los aparatos electrónicos que "
            "usamos hoy. Sin electricidad no existirían ni las computadoras ni internet."
        ),
        "icono": "⚡",
    },
    {
        "id": 3,
        "slug": "internet",
        "nombre": "Internet",
        "anio": "1969",
        "inventor": "ARPANET / Tim Berners-Lee (WWW, 1989)",
        "resumen": "Conectó al mundo entero y redefinió la comunicación y el comercio global.",
        "descripcion": (
            "Nacida como ARPANET, una red militar y académica, internet evolucionó hasta convertirse "
            "en la infraestructura central de la sociedad actual. La creación de la World Wide Web "
            "por Tim Berners-Lee en 1989 la hizo accesible al público general. Hoy permite la "
            "comunicación instantánea, el comercio electrónico, la educación a distancia y ha dado "
            "origen a industrias completas que antes no existían."
        ),
        "icono": "🌐",
    },
    {
        "id": 4,
        "slug": "inteligencia-artificial",
        "nombre": "Inteligencia Artificial",
        "anio": "1956 - actualidad",
        "inventor": "John McCarthy y otros pioneros",
        "resumen": "Está transformando la manera en que trabajamos, creamos y resolvemos problemas.",
        "descripcion": (
            "Desde los primeros programas de ajedrez hasta los modelos de lenguaje y visión actuales, "
            "la inteligencia artificial ha pasado de ser un experimento académico a una tecnología "
            "presente en la vida diaria: asistentes virtuales, diagnósticos médicos, vehículos "
            "autónomos y generación de contenido. Su impacto continúa expandiéndose y se considera "
            "una de las tecnologías con mayor potencial de transformación social y económica del "
            "siglo XXI."
        ),
        "icono": "🤖",
    },
    {
        "id": 5,
        "slug": "biotecnologia",
        "nombre": "Biotecnología",
        "anio": "1970s - actualidad",
        "inventor": "Científicos de diversas disciplinas",
        "resumen": "Ha revolucionado la medicina, la agricultura y la industria con avances en genética y biología molecular.",
        "descripcion": (
            "La biotecnología combina biología, química y tecnología para manipular organismos vivos."
        ),
        "icono": "🧬",
    }
]

# Vistas de la aplicación "tecnologias"
def inicio(request):
    destacadas = TECNOLOGIAS[:3]
    return render(request, "tecnologias/inicio.html", {"destacadas": destacadas})

# Vistas de la aplicación "tecnologias"
def listado(request):
    return render(request, "tecnologias/listado.html", {"tecnologias": TECNOLOGIAS})

# Vistas de la aplicación "tecnologias"
def detalle(request, tecnologia_id):
    tecnologia = next((t for t in TECNOLOGIAS if t["id"] == tecnologia_id), None) # Buscar la tecnología por ID
    if tecnologia is None:
        from django.http import Http404
        raise Http404("Tecnología no encontrada")
    return render(request, "tecnologias/detalle.html", {"tecnologia": tecnologia})
# Vistas de la aplicación "tecnologias"

def acerca(request):
    return render(request, "tecnologias/acerca.html")

def contacto(request):
    return render(request, "tecnologias/contacto.html")
