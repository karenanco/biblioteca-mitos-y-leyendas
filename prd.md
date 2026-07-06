# Product Requirement Document (PRD): Biblioteca de Mitos y Leyendas del Mundo

## 1. Información General del Proyecto
* **Nombre del Producto:** MythosLibrary (Biblioteca Global de Mitos y Leyendas)
* **Estado:** En Definición
* **Fecha:** Julio 2026
* **Tecnología Propuesta:** Python / Django (Vistas basadas en funciones - FBVs)

---

## 2. Objetivos del Producto
* **Objetivo Principal:** Crear una plataforma web interactiva y visual que funcione como una biblioteca digital interactiva, donde los usuarios puedan explorar el folklore, mitos y leyendas de 195 países del mundo.
* **Experiencia de Usuario (UX):** Representar de forma metafórica cada país como un **libro** físico dentro de estanterías o secciones agrupadas por **continentes**. Al seleccionar un libro, se abrirá la información folklórica respectiva de manera atractiva y concisa.

---

## 3. Características y Requisitos Funcionales

### 3.1. Vista de la Biblioteca (Home/Dashboard)
* La interfaz principal simulará una biblioteca clásica o moderna.
* Los libros estarán organizados obligatoriamente en secciones por **Continente** (América, Europa, Asia, África, Oceanía).
* Se listarán los **195 países** en total (con sus respectivos mitos asociados).
* Cada libro mostrará el nombre del país y su bandera o un diseño editorial representativo en el lomo/portada.

### 3.2. Vista de Detalle (Despliegue del Libro)
Al hacer clic en el libro de un país, se desplegarán sus mitos y leyendas con una descripción breve e interesante. A continuación se detalla la distribución de contenidos basada en la base de datos inicial:

| Continente | País | Mitos y Leyendas Clave |
| :--- | :--- | :--- |
| **Asia** | Afganistán | Peri, Div, Simurgh |
| **Asia** | Arabia Saudita | Los Jinn, El Ghoul, Bahamut, Roc (Rukh) |
| **Asia** | Armenia | Aralez, Shahmaran, Vishap |
| **Asia** | Azerbaiyán | Shahmaran, Div, Simurgh |
| **Asia** | Bangladés | Behula y Lakhindar, Rakshasa, Nishi |
| **Asia** | Baréin | Los Jinn del Golfo, Bahamut |
| **Asia** | Birmania | Los Nats, Belu, Galon |
| **Asia** | Brunéi | Orang Minyak, Hantu, Pontianak |
| **Asia** | Bután | Druk, Yeti, Deidades protectoras |
| **Asia** | Camboya | Neang Neak, Preah Ko Preah Keo, Arak |
| **Asia** | Catar | Umm Al Duwais, Jinn del desierto, Bahamut |
| **Asia** | China | Rey Mono, Nüwa, Dragón Chino, Huli Jing, Chang'e |
| **Asia** | Corea del Norte | Dokkebi, Gumiho, Haechi |
| **Asia** | Corea del Sur | Gumiho, Dokkebi, Cheonyeo Gwishin, Haechi, Bulgasari |
| **Asia** | Emiratos Árabes | Jinn, Umm Al Duwais, Bahamut |
| **Asia** | Filipinas | Aswang, Manananggal, Kapre, Tikbalang, Diwata |
| **Asia** | India | Rakshasa, Naga, Vetala, Yaksha, Garuda |
| **Asia** | Indonesia | Nyi Roro Kidul, Kuntilanak, Leak, Orang Bunian, Wewe Gombel |
| **Asia** | Irak | Gilgamesh, Humbaba, Anzû, Pazuzu |
| **Asia** | Irán | Simurgh, Div, Peri, Zahhak |
| **Asia** | Japón | Kitsune, Kappa, Tengu, Yuki-onna, Oni |
| **Asia** | Jordania | Jinn, Ghoul, Bahamut |
| **Asia** | Kazajistán | Albasty, Samruk, Zheztyrnak |
| **Asia** | Kirguistán | Alp Karakush, Jalmauz Kempir, Suu Eezi |
| **Asia** | Kuwait | Umm Al Duwais, Jinn del desierto, Bahamut |
| **Asia** | Laos | Naga, Phi Pop, Phi Krasue |
| **Asia** | Líbano | Adonis, Jinn, Ave Fénix |
| **Asia** | Malasia | Pontianak, Orang Minyak, Toyol, Penanggalan, Hantu Raya |
| **Asia** | Maldivas | Rannamaari, Jinn de las islas, Furēta |
| **Asia** | Mongolia | Olgoi-Khorkhoi, Garuda mongol, Erlik Khan |
| **Asia** | Nepal | Yeti, Lakhey, Kichkandi, Nagas |
| **Asia** | Omán | Jinn, Bahamut, Ghoul |
| **Asia** | Pakistán | Peri, Jinn, Churel, Div |
| **Asia** | Singapur | Pontianak, Toyol, Orang Bunian, Hantu |
| **Asia** | Siria | Ghoul, Jinn, Simurgh |
| **Asia** | Sri Lanka | Naga, Mahasona, Riri Yaka, Kinduri |
| **Asia** | Tailandia | Mae Nak Phra Khanong, Naga, Phi Krasue, Phi Pop, Garuda |
| **Asia** | Tayikistán | Peri, Div, Simurgh |
| **Asia** | Timor Oriental | El cocodrilo ancestral (Lafaek), Bei Malae, Espíritu de Ramelau |
| **Asia** | Turkmenistán | Div, Peri, Ajdarha (dragón) |
| **Asia** | Turquía | Shahmaran, Karakoncolos, Tepegöz, Simurgh, Alkarısı |
| **Asia** | Uzbekistán | Simurgh, Div, Peri, Albasti |
| **Asia** | Vietnam | Âu Cơ y Lạc Long Quân, Kim Quy, Sơn Tinh y Thủy Tinh, Ma Da |
| **Asia** | Yemen | Jinn, Ghoul, Roc (Rukh) |
| **Europa** | Albania | Rozafa, Zana, Ora |
| **Europa** | Alemania | Lorelei, El flautista de Hamelín, Erlkönig, Frau Holle, Rübezahl |
| **Europa** | Andorra | La Dama Blanca, Els Menairons |
| **Europa** | Austria | Krampus, Frau Perchta, Basilisco de Viena |
| **Europa** | Bélgica | Lange Wapper, Kludde, Dama Blanca de Amberes |
| **Europa** | Bielorrusia | Domovói, Rusalka, Leshy |
| **Europa** | Bosnia y Herz. | Vila, Drekavac, Mora |
| **Europa** | Bulgaria | Samodiva, Lamia, Zmey |
| **Europa** | Chipre | Digenis Akritas, Afrodita de Chipre, Lamia |
| **Europa** | Croacia | Vila, Mora, Veles |
| **Europa** | Dinamarca | Elfos daneses, Nisse, Draugen, Helhest |
| **Europa** | Eslovaquia | Vodník, Rusalka, Polednica |
| **Europa** | Eslovenia | Zlatorog, Kurent, Povodni Mož |
| **Europa** | España | La Santa Compaña, Hombre Pez de Liérganes, La Encantada, El Coco, Trasgu |
| **Europa** | Estonia | Kratt, Vanapagan, Suur Tõll |
| **Europa** | Finlandia | Väinämöinen, Louhi, Hiisi, Iku-Turso |
| **Europa** | Francia | La Bestia de Gévaudan, Melusina, Tarasca, Dama Blanca, Gargantúa |
| **Europa** | Georgia | Amirani, Devi, Ali |
| **Europa** | Grecia | Medusa, Minotauro, Hidra de Lerna, Caribdis y Escila, Pegaso |
| **Europa** | Hungría | Lidérc, Tündér, Garabonciás |
| **Europa** | Irlanda | Banshee, Leprechaun, Púca, Dullahan, Selkie |
| **Europa** | Islandia | Huldufólk (pueblo oculto), Yule Lads, Grýla, Gato de Yule |
| **Europa** | Italia | Befana, Tarantasio, Colapesce, Janara, Lariosauro |
| **Europa** | Letonia | Laima, Velns, Madre de los Bosques (Meža Māte) |
| **Europa** | Liechtenstein | La Dama Blanca de Vaduz, Enanos de los Alpes, Espíritus de las montañas |
| **Europa** | Lituania | Laumė, Aitvaras, Velnias, Eglė |
| **Europa** | Luxemburgo | Melusina, El Hombre de la Luna, Damas Blancas |
| **Europa** | Malta | La Dama Azul, Gigantes de Ġgantija, El Caballero Fantasma |
| **Europa** | Moldavia | Muma Pădurii, Zmeu, Iele |
| **Europa** | Mónaco | La Dama Blanca del Palacio, La Sirena de Mónaco |
| **Europa** | Montenegro | Vila, Zmaj, Drekavac |
| **Europa** | Noruega | Trolls, Draugr, Nøkken, Huldra, Kraken |
| **Europa** | Países Bajos | El Caballero Negro, Witte Wieven, Kludde, El Holandés Errante |
| **Europa** | Polonia | Smok Wawelski (Dragón de Wawel), Bazyliszek, Południca, Rusałka, Strzyga |
| **Europa** | Portugal | La Moura Encantada, El Gallo de Barcelos, La Santa Compaña, Adamastor |
| **Europa** | Reino Unido | El Rey Arturo, Nessie, Robin Hood, Black Shuck, Green Man |
| **Europa** | República Checa | Golem de Praga, Vodník, Polednice, Rusalka |
| **Europa** | Rumanía | Drácula, Strigoi, Muma Pădurii, Pricolici, Iele |
| **Europa** | Rusia | Baba Yagá, Koschéi el Inmortal, Domovói, Leshy, Rusalka |
| **Europa** | San Marino | Fantasma del Monte Titano, Dama Blanca de San Marino |
| **Europa** | Serbia | Vila, Vampiro, Drekavac, Ala |
| **Europa** | Suecia | Tomte, Näcken, Skogsrå, Trolls, Myling |
| **Europa** | Suiza | Tatzelwurm, Barbegazi, Dama Blanca de Chillon, Dragón del Monte Pilatus |
| **Europa** | Ucrania | Baba Yagá, Mavka, Rusalka, Domovyk, Chugaister |
| **Europa** | Vatícanos | La Guardia Angélica, La Scala Santa, El Fantasma del Papa Formoso |
| **África** | Angola | Kianda, La Serpiente Arcoíris, Espíritus Imbangala |
| **África** | Argelia | Aisha Kandisha, Los Djinn del Sahara, Amamellen |
| **África** | Benín | Dan (serpiente sagrada), Zangbeto, Mami Wata |
| **África** | Botsuana | Modimo, Tokoloshe, Mamlambo |
| **África** | Burkina Faso | Nyamé, Kinkirsi, Do |
| **África** | Burundi | Kiranga, Imandwa, Nyamuguma |
| **África** | Cabo Verde | Sirenas Criollas, Bruxas, Alma de los Navegantes |
| **África** | Camerún | Mami Wata, Jengu, Ekong |
| **África** | Chad | Sao (gigantes legendarios), Margaï, Espíritus del lago Chad |
| **África** | Comoras | Djinn de las islas, Mutsamudu, Espíritus marinos |
| **África** | Costa de Marfil | Goli, Mami Wata, Zamble |
| **África** | Egipto | Osiris, Isis, El Ave Bennu, Ammit, El Barquero del Nilo |
| **África** | Eritrea | Zar, Espíritus de las montañas, Hiena sobrenatural |
| **África** | Esuatini | Tokoloshe, Inkanyamba, Serpientes sagradas |
| **África** | Etiopía | Reina de Saba, Bouda, Zar, Arwe |
| **África** | Gabón | Ngi, Mvett, Mami Wata |
| **África** | Gambia | Kankurang, Mansa Wali, Jinn africanos |
| **África** | Ghana | Anansi, Mami Wata, Sasabonsam, Asanbosam |
| **África** | Guinea | Mami Wata, Ninkinanka, Espíritus Baga |
| **África** | Guinea-Bisáu | Iran (espíritus protectores), Ninkinanka, Mami Wata |
| **África** | Guinea Ecuat. | Eleng Ndem, Mami Wata, Abira |
| **África** | Kenia | Nandi Bear, Chemosit, Mngwa |
| **África** | Lesoto | Molimo, Tokoloshe, Serpiente del Maloti |
| **África** | Liberia | Nyancong, Mami Wata, Espíritus del bosque |
| **África** | Libia | Jinn del Sahara, Ghoul, Amamellen |
| **África** | Madagascar | Kalanoro, Trimobe, Vazimba |
| **África** | Malaui | Napolo, Mlondola, Espíritus ancestrales Chewa |
| **África** | Malí | Faro, Mousso Koroni, Ninkinanka |
| **África** | Marruecos | Aisha Kandisha, Jinn, Ghoul, El Hombre Azul del desierto |
| **África** | Mauricio | Tizan, La Dama Blanca de Curepipe, Espíritus del volcán |
| **África** | Mauritania | Jinn del Sahara, Hombres Azules, Ghoul |
| **África** | Mozambique | Nyaminyami, Espíritus Nguni, Mami Wata |
| **África** | Namibia | Hai-uri, Tokoloshe, Heitsi-Eibib |
| **África** | Níger | Ghoul del Sahara, Hauka, Espíritus del Aïr |
| **África** | Nigeria | Mami Wata, Ọ̀gbánje, Ekwensu, Sasabonsam |
| **África** | Rep. Centroaf. | Mami Wata, Ngi, Espíritus del bosque |
| **África** | Rep. del Congo | Emela-Ntouka, Mokele-Mbembe, Mami Wata |
| **África** | R. D. del Congo | Mokele-Mbembe, Kasai Rex, Emela-Ntouka, Mami Wata |
| **África** | Ruanda | Imanzi, Nyabinghi, Impundu |
| **África** | Santo Tomé y P. | Mami Wata, Espíritus del cacao, Tortuga sagrada |
| **África** | Senegal | Kankurang, Mami Wata, Ninki Nanka |
| **África** | Seychelles | Espíritu de Moyenne, Sirenas del Índico, Fantasmas piratas |
| **África** | Sierra Leona | Mami Wata, Bundo, Devil Bush |
| **África** | Somalia | Arawelo, Qori Ismaris, Jinn del Cuerno de África |
| **África** | Sudáfrica | Tokoloshe, Inkanyamba, Grootslang, Mamlambo, Lightning Bird |
| **África** | Sudán | Zar, Jinn del Nilo, Abu Rigl Maslukha |
| **África** | Sudán del Sur | Nyaliep, Espíritus Dinka, Cocodrilo sagrado |
| **África** | Tanzania | Popobawa, Nandi Bear, Mngwa, Shetani |
| **África** | Togo | Mami Wata, Zangbeto, Legba |
| **África** | Uganda | Bachwezi, Walumbe, Nambi |
| **África** | Yibuti | Jinn del desierto, Zar, Ayaanle |
| **África** | Zambia | Nyaminyami, Grootslang, Kalulu |
| **África** | Zimbabue | Nyaminyami, Tokoloshe, Grootslang, Mhondoro |
| **América** | Argentina | El Lobizón, La Luz Mala, El Familiar, La Salamanca, El Pombero |
| **América** | Bahamas | Chickcharney, Lusca, Hags |
| **América** | Barbados | Heartman, Steel Donkey, Rolling Calf |
| **América** | Belice | X'tabai, Tata Duende, Cadejo |
| **América** | Bolivia | El Tío de la Mina, Kantuta, Jichi, Supay |
| **América** | Brasil | Curupira, Boto Cor de Rosa, Boitatá, Iara, Saci-Pererê |
| **América** | Canadá | Wendigo, Ogopogo, Qalupalik, Sasquatch, Nanabozho |
| **América** | Chile | El Caleuche, El Trauco, La Pincoya, El Alicanto, El Tue-Tué |
| **América** | Colombia | El Mohán, La Madremonte, El Sombrerón, La Patasola, El Hombre Caimán |
| **América** | Costa Rica | La Cegua, La Tulevieja, El Cadejos, La Llorona |
| **América** | Cuba | La Luz de Yara, Madre de Aguas, Güije |
| **América** | Dominica | Soucouyant, Jumbie, Diablesse |
| **América** | Ecuador | Cantuña, Guagua Auca, Aya Huma, El Riviel |
| **América** | El Salvador | Siguanaba, Cipitío, Cadejo, La Carreta Chillona |
| **América** | Estados Unidos | Bigfoot, Mothman, Jersey Devil, Skinwalker, Paul Bunyan |
| **América** | Granada | La Diablesse, Soucouyant, Jumbie |
| **América** | Guatemala | El Sombrerón, La Siguanaba, El Cadejo, La Tatuana, El Duende |
| **América** | Guyana | Massacooramaan, Old Higue, Kanaima, Water Mama |
| **América** | Haití | Loup-Garou, Papa Bois, Zombis del vudú, La Sirène |
| **América** | Honduras | La Sucia, Cadejo, Duende, La Llorona |
| **América** | Jamaica | Rolling Calf, River Mumma, Duppy, Three-Finger Jack |
| **América** | México | La Llorona, El Nahual, El Chupacabras, Los Aluxes, La Pascualita |
| **América** | Nicaragua | La Mocuana, Cadejo, La Cegua, El Padre sin Cabeza |
| **América** | Panamá | La Tulivieja, La Tepesa, El Chivato, La India Dormida |
| **América** | Paraguay | Pombero, Luisón, Jasy Jateré, Ao Ao, Kurupí |
| **América** | Perú | Pishtaco, Yacumama, Tunche, Jarjacha, Muqui |
| **América** | Rep. Dominicana | La Ciguapa, Galipote, Bacá, La Jupía |
| **América** | San Cristóbal | Jumbie, Soucouyant, Monkey Man |
| **América** | San Vicente y G. | La Diablesse, Jumbie, Soucouyant |
| **América** | Santa Lucía | La Diablesse, Jumbie, Papa Bois |
| **América** | Surinam | Bakru, Watramama, Ampuku |
| **América** | Trinidad y Tob. | Douen, La Diablesse, Papa Bois, Soucouyant, Lagahoo |
| **América** | Uruguay | Lobizón, Luz Mala, Iemanjá, Churrinche |
| **América** | Venezuela | María Lionza, La Sayona, El Silbón, El Hachador Perdido, La Llorona |
| **Oceanía** | Australia | Serpiente Arcoíris, Bunyip, Yowie, Mimi, Tiddalik |
| **Oceanía** | Fiyi | Dakuwaqa, Degei, Veli |
| **Oceanía** | Islas Marshall | Letao, Lijebake, Enekoion |
| **Oceanía** | Islas Salomón | Adaro, Kakamora, Ngore |
| **Oceanía** | Kiribati | Nareau, Nei Tituaabine, Kaintikuaba |
| **Oceanía** | Micronesia | Olifat, Anulap, Isokelekel |
| **Oceanía** | Nauru | Areop-Enap, Eijebong |
| **Oceanía** | Nueva Zelanda | Māui, Taniwha, Patupaiarehe, Ponaturi |
| **Oceanía** | Palaos | Chuab, Milad, Delal a Kar |
| **Oceanía** | Papúa Nueva G. | Adaro, Dogai, Masalai |
| **Oceanía** | Samoa | Nafanua, Sina y la anguila, Tiʻitiʻi |
| **Oceanía** | Tonga | Maui, Hikuleʻo, Pulotu |
| **Oceanía** | Tuvalu | Te Pusi, Pulotu, Fantasmas del arrecife |
| **Oceanía** | Vanuatu | Qat, Nagasau, Tamate |
| **Territorios/Otros**| Antigua y Barbuda | Jumbie, La Dama de Betty's Hope |
| **Territorios/Otros**| Kosovo | Kulshedra, Ora, Zana |
| **Territorios/Otros**| Palestina | Jinn, Ghoul, La Hiena de Palestina |

> *Nota:* El sistema validará lógicamente que los países restantes hasta completar los 195 posean estructuras vacías iniciales o mitos por defecto si no están explícitos en el listado base inicial.

---

## 4. Arquitectura y Modelado Técnico (Django)

El backend será desarrollado con el framework Django utilizando **Vistas basadas en funciones (FBVs)**.

### 4.1. Models (`models.py`)
```python
from django.db import models

class Continente(models.Model):
    NOMBRE_CHOICES = [
        ('AF', 'África'),
        ('AS', 'Asia'),
        ('EU', 'Europa'),
        ('AM', 'América'),
        ('OC', 'Oceanía'),
    ]
    nombre = models.CharField(max_length=2, choices=NOMBRE_CHOICES, unique=True)

    def __str__(self):
        return self.get_nombre_display()

class Pais(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    continente = models.ForeignKey(Continente, on_delete=models.CASCADE, related_name='paises')
    codigo_iso = models.CharField(max_length=3, blank=True, null=True) # Opcional para banderas

    class Meta:
        verbose_name_plural = "Países"

    def __str__(self):
        return self.nombre

class MitoLeyenda(models.Model):
    titulo = models.CharField(max_length=150)
    pais = models.ForeignKey(Pais, on_delete=models.CASCADE, related_name='mitos')
    descripcion = models.TextField(help_text="Breve e interesante descripción del mito.")

    def __str__(self):
        return f"{self.titulo} ({self.pais.nombre})"

4.2. Views (views.py - Basadas en Funciones)

from django.shortcuts import render, get_object_or_404
from .models import Continente, Pais

def biblioteca_home(request):
    """Vista principal que agrupa los libros (países) por continente"""
    continentes = Continente.objects.prefetch_related('paises').all()
    context = {
        'continentes': continentes
    }
    return render(request, 'mitos/biblioteca_home.html', context)

def detalle_libro_pais(request, pais_id):
    """Vista para desplegar los mitos y leyendas de un país específico"""
    pais = get_object_or_404(Pais.objects.prefetch_related('mitos'), id=pais_id)
    context = {
        'pais': pais,
        'mitos': pais.mitos.all()
    }
    return render(request, 'mitos/detalle_libro.html', context)

4.3. URLs (urls.py)

from django.urls import path
from . import views

urlpatterns = [
    path('', views.biblioteca_home, name='biblioteca_home'),
    path('libro/<int:pais_id>/', views.detalle_libro_pais, name='detalle_libro_pais'),
]

5. Estructura de Documentación (/docs)

El proyecto mantendrá una carpeta raíz denominada docs/ dedicada al seguimiento del ciclo de vida y extensiones futuras. Los archivos requeridos en esta carpeta son:

mi_proyecto_root/
└── docs/
    ├── progreso.md              # Registro de hitos completados y control de versiones del desarrollo.
    └── futuras_implementaciones.md # Roadmap de funcionalidades planificadas (votos, buscador, filtros).

Plantilla Básica para docs/progreso.md

# Control de Progreso del Proyecto

## [Fase 1] - Setup e Infraestructura
- [ ] Creación del proyecto Django y APP Mitos.
- [ ] Implementación de modelos (Continente, Pais, MitoLeyenda).
- [ ] Carga del Script de Inicialización de datos (195 países y mitos semilla).

## [Fase 2] - Desarrollo de Lógica (FBVs)
- [ ] Configuración del enrutamiento de URLs.
- [ ] Programación de la vista `biblioteca_home`.
- [ ] Programación de la vista `detalle_libro_pais`.

Plantilla Básica para docs/futuras_implementaciones.md

# Roadmap y Futuras Implementaciones

## 1. Buscador Global Inteligente
* Permitir búsquedas dinámicas en la biblioteca por nombre de criatura o mito sin necesidad de abrir el libro del país.

## 2. Gamificación e Interacción
* **Marcadores:** Permitir a usuarios registrados guardar libros en su estante de "Leídos".
* **Sistema de Reseñas:** Sistema de puntuación de 1 a 5 estrellas para medir la popularidad de los mitos por país.

