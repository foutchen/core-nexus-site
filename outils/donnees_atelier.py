"""Données de la rubrique « Atelier » (projets pratiques Arduino et ESP32). Lues par outils/atelier.py.
Deux parties séparées mais liées : « elec » (électronique et embarqué) et « meca » (mécanique, menuiserie, robotique).
Chaque projet : le concept, la datasheet du composant clé, le matériel, le câblage, les étapes, un code de départ,
les pièges, les liens vers l'autre partie et les sources. Les valeurs de datasheet viennent des fiches des fabricants
citées dans « sources » ; les relire avant de modifier un chiffre."""

POLE = {1: ('mecanique-et-structures', 'Mécanique et structures', '#2F5D8A', '#E3ECF5'),
        3: ('electricite-et-automatisme', 'Électricité et automatisme', '#8A6200', '#F4EAD0'),
        4: ('numerique-et-ia', 'Numérique et IA', '#2A7262', '#DDEFEA')}

PARTIES = {'elec': ('Partie 1', 'Électronique et embarqué', "Capteurs, cartes et code : on apprend à lire une datasheet, à dessiner un circuit imprimé, puis à connecter et à faire « réfléchir » un montage."),
           'meca': ('Partie 2', 'Mécanique, menuiserie et robotique', "Ici, l'électronique devient un outil. Le sujet principal est mécanique : débit d'air, précision d'une machine, couple d'un bras, déformation d'un métal.")}

IMPRESSION_3D = '/mecanique/#p20'   # rubrique impression 3D du pôle Mécanique (pièces, boîtiers, supports)

PROJETS = [
 dict(
  code='E1', partie='elec', pole=3, slug='station-meteo-esp32', niveau='Débutant', duree='Une soirée',
  titre="La station météo ESP32", sous="Ou comment lire une datasheet en 5 minutes",
  carte="Un ESP32 et un capteur BME280 : température, humidité et pression sur une page web.",
  lede="Un ESP32, un capteur BME280 et quatre fils : la température, l'humidité et la pression s'affichent sur votre téléphone. Et au passage, on apprend à lire la fiche technique d'un composant avant de le brancher.",
  croquis=dict(blocs=[('BME280', 'capteur'), ('ESP32', 'Wi-Fi'), ('Téléphone', 'page web')], liens=['I2C', 'Wi-Fi'], note="3 mesures, 4 fils, 1 page web"),
  concept_titre="Le concept : lire une datasheet",
  concept=["Une <b>datasheet</b> (fiche technique) est le mode d'emploi officiel d'un composant, écrit par son fabricant. Elle paraît longue, mais quatre rubriques suffisent pour un premier montage.",
           "<b>1. Les valeurs maximales absolues</b> (<i>Absolute maximum ratings</i>) : les limites à ne jamais dépasser, sous peine de détruire le composant. <b>2. Les conditions de fonctionnement</b> (<i>Operating conditions</i>) : la plage dans laquelle les performances sont garanties. <b>3. Le brochage</b> (<i>Pinout</i>) : le rôle de chaque patte. <b>4. Le schéma d'application</b> (<i>Typical application</i>) : le montage recommandé, à recopier."],
  image="Les valeurs maximales, c'est la ligne rouge du compte-tours : on peut l'approcher, jamais y rester. Les conditions de fonctionnement, c'est le régime normal du moteur.",
  formule=None,
  ds_nom="BME280 (Bosch Sensortec)",
  ds_intro="Capteur combiné de température, d'humidité et de pression. Voici les lignes à repérer dans sa fiche :",
  ds=[("Tension d'alimentation", "1,71 à 3,6 V", "Jamais de 5 V direct sur la puce nue. Beaucoup de modules ajoutent un régulateur : vérifier le sien."),
      ("Communication", "I2C ou SPI", "En I2C, deux fils suffisent : SDA (données) et SCL (horloge)."),
      ("Adresse I2C", "0x76 ou 0x77", "Selon la patte SDO : à la masse = 0x76, au plus = 0x77. Première cause de « capteur introuvable »."),
      ("Plages de mesure", "−40 à +85 °C · 0 à 100 % · 300 à 1100 hPa", "Largement assez pour une station d'intérieur ou d'extérieur abrité."),
      ("Précision typique", "±1 °C · ±3 % d'humidité · ±1 hPa", "Une station météo de loisir, pas un instrument de laboratoire."),
      ("Courant en veille", "0,1 µA", "Idéal pour un montage sur pile qui se réveille de temps en temps.")],
  materiel=["Une carte ESP32 (type DevKit, 30 ou 38 broches)", "Un module BME280 en version I2C (4 broches : VIN, GND, SCL, SDA)", "Une plaque d'essai et 4 fils de liaison", "Un câble USB de données et un ordinateur avec l'IDE Arduino"],
  cablage=[("VIN (ou VCC)", "3V3", "Alimentation 3,3 V"), ("GND", "GND", "Masse commune"), ("SCL", "GPIO 22", "Horloge I2C (broche par défaut)"), ("SDA", "GPIO 21", "Données I2C (broche par défaut)")],
  cablage_tetes=("BME280", "ESP32", "Rôle"),
  etapes=[("Installer", "Dans l'IDE Arduino, ajouter les cartes ESP32 (Espressif) puis les bibliothèques « Adafruit BME280 » et « Adafruit Unified Sensor »."),
          ("Câbler", "Relier les 4 fils du tableau, carte débranchée. Vérifier deux fois l'alimentation : 3V3, pas 5 V."),
          ("Tester le capteur", "Téléverser le code de départ. Le moniteur série (115200 bauds) doit afficher les trois mesures toutes les deux secondes."),
          ("Ajouter la page web", "Suivre le tutoriel de référence : l'ESP32 se connecte au Wi-Fi et sert une page avec les mesures."),
          ("Améliorer", "Ajouter un graphique de l'historique, puis loger le tout dans un boîtier ventilé imprimé en 3D.")],
  code_titre="Code de départ : lire le capteur",
  prog='''#include <Wire.h>
#include <Adafruit_Sensor.h>
#include <Adafruit_BME280.h>

Adafruit_BME280 bme;                 // capteur en I2C

void setup() {
  Serial.begin(115200);
  if (!bme.begin(0x76)) {            // essayer 0x77 si rien ne répond
    Serial.println("BME280 introuvable : vérifier câblage et adresse");
    while (true) delay(1000);
  }
}

void loop() {
  Serial.print(bme.readTemperature());        Serial.print(" °C  ");
  Serial.print(bme.readHumidity());           Serial.print(" %  ");
  Serial.print(bme.readPressure() / 100.0F);  Serial.println(" hPa");
  delay(2000);
}''',
  pieges=["<b>BMP280 ou BME280 ?</b> Le BMP280, presque identique à l'œil, ne mesure pas l'humidité. Vérifier le marquage à l'achat.",
          "<b>Capteur introuvable :</b> essayer l'autre adresse (0x77), puis vérifier que SDA et SCL ne sont pas inversés.",
          "<b>Température trop haute :</b> l'ESP32 chauffe. Éloigner le capteur de quelques centimètres de la carte."],
  liens=[('M4', "Même ESP32 et même page web pour afficher le poids de la balance."), ('E2', "La suite : transformer ce montage en vrai circuit imprimé."), ('3D', "Un boîtier ventilé imprimé en 3D pour protéger le capteur."), ('PLAN#boitier-station-meteo', 'Le plan coté du boîtier de la station météo, avec les fichiers STL et STEP.')],
  sources=[("SparkFun, « How to Read a Datasheet »", "https://sparkfun.com/tutorials/223"),
           ("Random Nerd Tutorials (Rui et Sara Santos), « ESP32 Web Server with BME280 »", "https://randomnerdtutorials.com/esp32-web-server-with-bme280/"),
           ("Bosch Sensortec, fiche technique du BME280", "https://www.bosch-sensortec.com/en/products/environmental-sensors/humidity-sensors-bme280/"),
           ("DigiKey, « How To Read A Datasheet », vidéo de Becky Stern", "https://www.digikey.com/en/videos/d/digi-key-electronics/how-to-read-a-datasheet-electronics-with-becky-stern-digikey")],
  question="Quel est le premier composant dont vous avez dû lire la fiche technique ?"),

 dict(
  code='E2', partie='elec', pole=3, slug='premier-circuit-imprime-kicad', niveau='Intermédiaire', duree='Deux à trois week-ends',
  titre="Dessiner son premier circuit imprimé", sous="De la plaque d'essai à la vraie carte, avec KiCad",
  carte="La station météo devient une vraie carte, dessinée dans KiCad (gratuit) et fabriquée en ligne.",
  lede="Un montage sur plaque d'essai finit toujours par se débrancher. On transforme la station météo en vraie carte électronique : dessinée dans KiCad, logiciel libre et gratuit, puis fabriquée par un atelier en ligne.",
  croquis=dict(blocs=[('Schéma', 'symboles'), ('Routage', 'pistes'), ('Gerber', 'fabrication')], liens=['empreintes', 'DRC'], note="du schéma à la carte en 4 étapes"),
  concept_titre="Le concept : du schéma au circuit imprimé",
  concept=["Un <b>circuit imprimé</b> (PCB) est une plaque isolante sur laquelle des pistes de cuivre remplacent les fils. On le conçoit en quatre étapes.",
           "<b>1. Le schéma :</b> on relie des symboles, comme sur le papier. <b>2. Les empreintes :</b> à chaque symbole, on associe la forme réelle du composant à souder. <b>3. Le placement et le routage :</b> on dispose les composants, puis on trace les pistes. <b>4. Les fichiers de fabrication</b> (Gerber et perçages) : on les envoie au fabricant."],
  image="Le schéma, c'est le plan du métro : il montre qui est relié à qui. Le circuit imprimé, c'est la carte de la ville : il montre où passent vraiment les rails.",
  formule=("Deux contrôles automatiques avant de fabriquer", "ERC (règles électriques du schéma) puis DRC (règles de dessin de la carte) : zéro erreur avant d'envoyer les fichiers."),
  ds_nom="Module ESP32-WROOM-32E (Espressif)",
  ds_intro="La fiche du module et le guide de conception d'Espressif disent comment l'implanter sur une carte :",
  ds=[("Tension d'alimentation", "3,0 à 3,6 V", "Un régulateur 3,3 V est obligatoire entre le 5 V de l'USB et le module."),
      ("Courant de l'alimentation", "500 mA ou plus", "Le Wi-Fi tire de brèves pointes de courant : un régulateur trop faible fait redémarrer la carte."),
      ("Condensateurs de découplage", "10 µF et 0,1 µF", "À placer au plus près de la broche 3V3 du module."),
      ("Zone d'antenne", "Sans cuivre, au bord de la carte", "Ni piste ni plan de masse sous l'antenne, sinon la portée Wi-Fi s'effondre."),
      ("Broches de démarrage", "GPIO 0, 2, 5, 12 et 15", "Leur niveau est lu à la mise sous tension : ne pas y brancher n'importe quoi."),
      ("Broches réservées", "GPIO 6 à 11 · GPIO 34 à 39", "6 à 11 servent à la mémoire flash interne ; 34 à 39 sont des entrées seulement.")],
  materiel=["Un ordinateur avec KiCad (gratuit, Windows, macOS, Linux)", "Le montage E1 qui fonctionne sur plaque d'essai", "Un module ESP32-WROOM-32E, un régulateur 3,3 V, un connecteur USB, résistances et condensateurs", "Un fer à souder à panne fine, de l'étain et une pince brucelles"],
  cablage=[("Alimentation", "USB 5 V → régulateur 3,3 V → module", "Condensateurs en entrée et en sortie du régulateur"), ("Démarrage", "EN : résistance de 10 kΩ vers 3V3 et condensateur de 1 µF vers la masse", "Montage recommandé par Espressif"), ("Programmation", "Boutons BOOT (GPIO 0) et RESET (EN)", "Ou un convertisseur USB-série"), ("Capteur", "Connecteur 4 broches : 3V3, GND, GPIO 21, GPIO 22", "Le BME280 du projet E1")],
  cablage_tetes=("Bloc du schéma", "Ce qu'on dessine", "Remarque"),
  etapes=[("Dessiner le schéma", "Placer le module, le régulateur, le connecteur USB et le connecteur du capteur. Nommer les liaisons (3V3, GND, SDA, SCL). Lancer l'ERC."),
          ("Choisir les empreintes", "Pour un premier projet, prendre des composants faciles à souder à la main : boîtiers 0805 ou traversants."),
          ("Placer et router", "L'antenne au bord de la carte, les condensateurs contre le module. Pistes de signal de 0,25 mm, pistes d'alimentation plus larges, plan de masse sur la face arrière."),
          ("Vérifier", "Lancer le DRC, regarder la carte en 3D, imprimer à l'échelle 1 pour poser les composants sur le papier."),
          ("Fabriquer et souder", "Exporter les fichiers Gerber et de perçage, commander, puis souder du plus petit composant au plus grand."),
          ("Mettre en service", "Avant de poser le module : mesurer le 3,3 V au multimètre. Ensuite seulement, souder l'ESP32 et téléverser le code E1.")],
  code_titre=None, prog=None,
  pieges=["<b>Empreinte à l'envers ou mauvais boîtier :</b> l'erreur la plus fréquente. Comparer chaque empreinte à la fiche du composant.",
          "<b>Pas de points de test :</b> prévoir des pastilles pour mesurer 3V3 et GND, et un accès aux broches de programmation.",
          "<b>Trous de fixation oubliés :</b> la carte doit entrer dans son boîtier. Coter son contour et ses trous comme une pièce mécanique."],
  liens=[('M3', "La même méthode donne une carte de commande propre pour le bras robot."), ('M4', "Une petite carte pour l'ESP32 et l'amplificateur de la balance."), ('3D', "Le boîtier se dessine autour de la carte : mêmes cotes, mêmes trous.")],
  sources=[("KiCad, « Getting Started in KiCad » (documentation officielle, version 9)", "https://docs.kicad.org/9.0/en/getting_started_in_kicad/"),
           ("MIT, cours de PCB, « Lab 01 : Introduction to PCB Software (KiCad) »", "https://pcb.mit.edu/labs/lab_01_KiCAD"),
           ("Espressif, « ESP32 Hardware Design Guidelines »", "https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/"),
           ("Espressif, fiche technique du module ESP32-WROOM-32E", "https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf")],
  question="Plaque d'essai, plaque à trous ou circuit imprimé : avec quoi finissez-vous vos montages ?"),

 dict(
  code='E3', partie='elec', pole=3, slug='compteur-energie-connecte', niveau='Intermédiaire', duree='Un week-end',
  titre="Le compteur d'énergie connecté", sous="Domotique : savoir enfin ce que consomme un appareil",
  carte="Un ESP32 et un module PZEM-004T suivent la consommation d'un circuit dans Home Assistant.",
  lede="Combien consomme vraiment le chauffe-eau, le climatiseur ou la scie de l'atelier ? Un ESP32 et un module de mesure PZEM-004T envoient tension, courant, puissance et énergie à Home Assistant, sans écrire une ligne de C.",
  danger="Ce projet touche au secteur (230 V). Tout branchement se fait hors tension, disjoncteur coupé et vérifié, dans un boîtier fermé, par une personne habilitée. En cas de doute, faites réaliser le raccordement par un électricien.",
  croquis=dict(blocs=[('PZEM-004T', 'mesure'), ('ESP32', 'ESPHome'), ('Home', 'Assistant')], liens=['Modbus', 'Wi-Fi'], note="U, I, P, énergie et cos φ"),
  concept_titre="Le concept : puissance active, apparente et cos φ",
  concept=["En courant alternatif, multiplier la tension par le courant donne la <b>puissance apparente</b> S, en voltampères (VA). Mais seule une partie fait un travail utile : la <b>puissance active</b> P, en watts (W), celle que le compteur facture aux particuliers.",
           "Le rapport entre les deux est le <b>facteur de puissance</b>, ou cos φ. Une résistance chauffante a un cos φ de 1 ; un moteur peu chargé peut descendre vers 0,5."],
  image="Un verre de bière : la bière, c'est la puissance active, celle qui désaltère. La mousse, c'est la puissance réactive. Le verre entier, c'est la puissance apparente.",
  formule=("La formule à retenir", "P = U × I × cos φ   ·   Énergie (kWh) = P (kW) × durée (h)"),
  ds_nom="PZEM-004T version 3.0 (Peacefair)",
  ds_intro="Module de mesure pour courant alternatif, avec un tore à enfiler autour d'un seul conducteur :",
  ds=[("Tension mesurée", "80 à 260 V", "Convient aux réseaux 230 V, 50 Hz."),
      ("Courant mesuré", "0 à 100 A (version à tore)", "Il existe aussi une version 10 A à shunt intégré."),
      ("Grandeurs fournies", "Tension, courant, puissance active, énergie, fréquence, cos φ", "Le module fait les calculs ; l'ESP32 se contente de lire."),
      ("Précision", "0,5 %", "Largement suffisant pour suivre une consommation."),
      ("Communication", "Série TTL, 9600 bauds, protocole Modbus-RTU", "Quatre broches côté basse tension : 5V, RX, TX, GND."),
      ("Isolation", "Optocoupleurs entre le secteur et la liaison série", "La partie ESP32 reste en très basse tension.")],
  materiel=["Une carte ESP32", "Un module PZEM-004T v3.0 avec son tore de mesure", "Un boîtier isolant fermé et des bornes de raccordement", "Un serveur Home Assistant avec le module ESPHome"],
  cablage=[("5V", "5V (VIN)", "Alimentation de la liaison série du module"), ("GND", "GND", "Masse commune, côté basse tension"), ("TX", "GPIO 16 (RX2)", "Données du module vers l'ESP32"), ("RX", "GPIO 17 (TX2)", "Données de l'ESP32 vers le module"), ("Bornes secteur et tore", "Phase et neutre du circuit mesuré", "Hors tension. Le tore entoure un seul conducteur.")],
  cablage_tetes=("PZEM-004T", "ESP32", "Rôle"),
  etapes=[("Préparer ESPHome", "Créer un nouvel appareil ESP32 dans ESPHome et le flasher une première fois par USB."),
          ("Câbler la basse tension", "Relier les 4 fils de la liaison série. Vérifier les niveaux de tension de votre module avant de relier sa sortie TX à l'ESP32, qui travaille en 3,3 V."),
          ("Raccorder le secteur", "Hors tension : phase et neutre sur les bornes de mesure, tore autour de la phase seule."),
          ("Configurer", "Ajouter la configuration ci-dessous, téléverser par Wi-Fi."),
          ("Exploiter", "Dans Home Assistant, ajouter le capteur d'énergie au tableau de bord « Énergie » et suivre la consommation jour par jour.")],
  code_titre="Configuration ESPHome (YAML)",
  prog='''uart:
  tx_pin: GPIO17
  rx_pin: GPIO16
  baud_rate: 9600

modbus:

sensor:
  - platform: pzemac
    voltage:
      name: "Tension"
    current:
      name: "Courant"
    power:
      name: "Puissance"
    energy:
      name: "Energie"
    frequency:
      name: "Frequence"
    power_factor:
      name: "Facteur de puissance"
    update_interval: 10s''',
  pieges=["<b>Le tore autour du câble entier :</b> la phase et le neutre s'annulent, le courant lu est nul. Le tore n'entoure qu'un seul conducteur.",
          "<b>RX et TX inversés :</b> le TX de l'un va sur le RX de l'autre.",
          "<b>Un montage ouvert sur la table :</b> jamais sur du 230 V. Boîtier fermé avant la mise sous tension."],
  liens=[('M1', "Même principe de mesure du courant pour détecter le démarrage d'une machine."), ('E1', "La méthode de lecture de datasheet, appliquée ici au module de mesure."), ('E2', "Une carte propre pour l'ESP32 et ses borniers.")],
  sources=[("ESPHome, documentation du composant « PZEM-004T V3 Energy Monitor » (pzemac)", "https://esphome.io/components/sensor/pzemac/"),
           ("esp32.co.uk, « ESP32 PZEM-004T Energy Monitor (ESPHome & MQTT) »", "https://esp32.co.uk/esp32-pzem-004t-energy-monitor-esphome-mqtt/"),
           ("DigiKey Maker.io, « Build a DIY Whole Home Energy Monitor with ESPHome and Home Assistant »", "https://www.digikey.co.uk/en/maker/projects/build-a-diy-whole-home-energy-monitor-with-esphome-and-home-assistant/be84610c06894f87a0f75bd443de7992"),
           ("DeepBlue Embedded, « Home Assistant Energy Power Monitor, ESP32 and ESPHome »", "https://deepbluembedded.com/home-assistant-energy-power-monitor-esp32-sct013-zmpt101b-esphome/")],
  question="Quel appareil de votre maison ou de votre atelier aimeriez-vous mesurer en premier ?"),

 dict(
  code='E4', partie='elec', pole=4, slug='ia-embarquee-reconnaissance-vocale', niveau='Intermédiaire', duree='Un week-end',
  titre="Un ESP32 qui reconnaît la voix", sous="L'IA embarquée : un mot-clé, sans Internet",
  carte="Une carte XIAO ESP32-S3 Sense reconnaît un mot-clé et allume une lampe, sans connexion.",
  lede="Une intelligence artificielle qui tient sur une puce de quelques euros et fonctionne sans Internet : on entraîne un petit modèle à reconnaître un mot-clé, puis on le charge dans un ESP32-S3 qui allume une lampe à la voix.",
  croquis=dict(blocs=[('Micro', '16 kHz'), ('ESP32-S3', 'modèle IA'), ('Relais', 'lampe')], liens=['spectre', 'décision'], note="tout se passe dans la puce"),
  concept_titre="Le concept : l'IA embarquée (TinyML)",
  concept=["Un modèle d'IA se fabrique en deux temps. <b>L'entraînement</b>, gourmand en calcul, se fait sur un ordinateur ou dans le nuage. <b>L'inférence</b>, c'est-à-dire l'utilisation du modèle, peut ensuite tourner sur une toute petite puce : c'est le <b>TinyML</b>.",
           "Pour reconnaître un mot, la puce ne compare pas des sons. Elle découpe une seconde d'audio en tranches, calcule pour chacune les fréquences présentes, et obtient une sorte d'image du son (un <b>spectrogramme</b>, ici sous forme de coefficients MFCC). Un petit réseau de neurones classe cette image : « oui », « non », « bruit »."],
  image="Apprendre à reconnaître une chanson prend des années d'écoute. La reconnaître ensuite à la radio prend une seconde. L'entraînement est lourd, l'inférence est légère.",
  formule=("La chaîne de traitement", "Son (16 kHz) → fenêtre d'une seconde → MFCC → réseau de neurones → mot-clé reconnu"),
  ds_nom="Seeed Studio XIAO ESP32-S3 Sense",
  ds_intro="Une carte de la taille d'un timbre, avec micro et caméra. Les lignes utiles de sa fiche :",
  ds=[("Processeur", "ESP32-S3, double cœur à 240 MHz", "Dispose d'instructions vectorielles qui accélèrent les calculs de réseaux de neurones."),
      ("Mémoire", "8 Mo de PSRAM et 8 Mo de flash", "De quoi loger le modèle et les tampons audio."),
      ("Microphone", "Micro numérique PDM intégré", "Horloge sur GPIO 42, données sur GPIO 41 : rien à câbler."),
      ("Sans fil", "Wi-Fi 2,4 GHz et Bluetooth LE", "Inutile ici : la reconnaissance se fait hors ligne."),
      ("Tension des entrées-sorties", "3,3 V", "Le relais doit accepter une commande en 3,3 V."),
      ("Lecteur de carte microSD", "Sur la carte d'extension", "Pratique pour enregistrer ses échantillons de voix.")],
  materiel=["Une carte XIAO ESP32-S3 Sense (avec sa carte d'extension micro et caméra)", "Un câble USB-C de données", "Un module relais commandable en 3,3 V, ou une simple LED pour commencer", "Un compte gratuit Edge Impulse et l'IDE Arduino"],
  cablage=[("Micro PDM", "Intégré (GPIO 42 et 41)", "Aucun fil"), ("LED de test", "LED intégrée de la carte", "Pour valider avant de brancher un relais"), ("Relais : IN", "Une sortie libre, par exemple D1", "Commande de la lampe"), ("Relais : VCC et GND", "3V3 ou 5V selon le module, et GND", "Lire la fiche du module relais")],
  cablage_tetes=("Élément", "XIAO ESP32-S3 Sense", "Rôle"),
  etapes=[("Collecter", "Enregistrer une centaine d'exemples d'une seconde par classe : le mot-clé, d'autres mots, et du bruit de fond. Varier les voix et les distances."),
          ("Concevoir", "Dans Edge Impulse, créer une « impulsion » : fenêtre d'une seconde, bloc MFCC, puis classification."),
          ("Entraîner et tester", "Lancer l'entraînement, regarder la matrice de confusion, tester avec des enregistrements jamais vus."),
          ("Déployer", "Exporter le modèle en bibliothèque Arduino, l'ajouter à l'IDE, ouvrir l'exemple fourni pour le micro de la carte."),
          ("Agir", "Quand le score du mot-clé dépasse un seuil (par exemple 0,8), allumer la LED, puis le relais.")],
  code_titre="Principe de la décision (à placer dans l'exemple exporté par Edge Impulse)",
  prog='''// "result" contient un score entre 0 et 1 pour chaque classe du modèle.
// L'exemple généré par Edge Impulse remplit cette structure à chaque seconde d'écoute.
const float SEUIL = 0.80;

for (size_t i = 0; i < EI_CLASSIFIER_LABEL_COUNT; i++) {
  if (strcmp(result.classification[i].label, "lumiere") == 0 &&
      result.classification[i].value > SEUIL) {
    digitalWrite(LED_BUILTIN, LOW);   // LED intégrée de la XIAO : active à l'état bas
  }
}''',
  pieges=["<b>Trop peu de bruit de fond dans les données :</b> le modèle croit entendre le mot-clé partout. La classe « bruit » compte autant que le mot.",
          "<b>Une seule voix à l'entraînement :</b> il ne reconnaîtra que vous. Faire parler la famille et les collègues.",
          "<b>Un seuil trop bas :</b> déclenchements intempestifs. Monter le seuil, ou exiger deux détections de suite."],
  liens=[('M3', "Commander le bras robot à la voix : « attrape », « repos »."), ('M1', "Lancer l'aspiration de l'atelier sans poser les outils."), ('E2', "La XIAO se soude à plat sur une carte : un bon exercice de circuit imprimé.")],
  sources=[("Seeed Studio, « XIAO ESP32S3 Sense : Keyword Spotting »", "https://wiki.seeedstudio.com/xiao_esp32s3_keyword_spotting/"),
           ("Marcelo Rovai, laboratoire « Keyword Spotting (KWS) » du livre Machine Learning Systems (Harvard)", "https://www.mlsysbook.ai/contents/labs/seeed/xiao_esp32s3/kws/kws"),
           ("Marcelo Rovai, « TinyML Made Easy : Keyword Spotting » (Hackster)", "https://www.hackster.io/mjrobot/tinyml-made-easy-keyword-spotting-kws-5fa6e7"),
           ("Seeed Studio, présentation de la carte XIAO ESP32S3 Sense", "https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/")],
  question="Quel geste de votre quotidien aimeriez-vous commander à la voix, sans Internet ?"),

 dict(
  code='M1', partie='meca', pole=1, slug='aspiration-atelier-automatique', niveau='Intermédiaire', duree='Deux week-ends',
  titre="L'aspiration d'atelier qui démarre toute seule", sous="Menuiserie : la scie démarre, l'aspirateur suit",
  carte="Un capteur de courant détecte la machine, l'Arduino lance l'aspirateur et ouvre la bonne vanne.",
  lede="En menuiserie, on oublie toujours d'allumer l'aspirateur ou d'ouvrir la bonne vanne. Ici, un capteur de courant détecte le démarrage de la machine : l'Arduino lance l'aspiration et ouvre la vanne du bon conduit.",
  danger="La scie et l'aspirateur sont sur le secteur (230 V). Le capteur de courant et le relais se câblent hors tension, dans un boîtier fermé. Le relais doit être dimensionné pour le courant de démarrage de l'aspirateur.",
  croquis=dict(blocs=[('Scie', 'courant'), ('Arduino', 'décide'), ('Aspirateur', '+ vanne')], liens=['ACS712', 'relais'], note="une seule vanne ouverte à la fois"),
  concept_titre="Le concept : débit, vitesse et pertes de charge",
  concept=["Pour emporter les copeaux, l'air doit aller vite : on vise environ <b>20 m/s</b> dans les conduits d'un atelier bois. Le débit est le produit de cette vitesse par la section du conduit.",
           "Chaque coude, chaque mètre de tuyau, chaque flexible freine l'air : ce sont les <b>pertes de charge</b>, qui croissent comme le carré de la vitesse. Si toutes les vannes sont ouvertes, le débit se partage, la vitesse chute dans chaque branche et les copeaux se déposent. D'où la règle : <b>une seule vanne ouverte, celle de la machine qui tourne</b>."],
  image="Boire avec une paille percée de trous : on aspire fort, et presque rien ne monte. Fermer les vannes inutiles, c'est boucher les trous.",
  formule=("Le calcul à faire", "Q = v × S. Conduit de 100 mm : S = 0,00785 m². À 20 m/s, Q = 0,157 m³/s, soit environ 565 m³/h."),
  ds_nom="ACS712 (Allegro MicroSystems)",
  ds_intro="Capteur de courant à effet Hall : le courant passe dans le capteur, qui en donne une image en tension.",
  ds=[("Alimentation", "5 V", "Directement sur le 5 V de l'Arduino."),
      ("Sensibilité", "185 mV/A (5 A) · 100 mV/A (20 A) · 66 mV/A (30 A)", "Choisir le calibre au-dessus du courant de la machine."),
      ("Sortie à courant nul", "La moitié de l'alimentation, soit 2,5 V", "Le signal oscille autour de 2,5 V en alternatif."),
      ("Isolation", "2,4 kV efficaces entre puissance et mesure", "Le circuit de l'Arduino est séparé du secteur."),
      ("Résistance du conducteur", "1,2 mΩ", "Presque aucune perte dans le circuit de puissance."),
      ("Résolution avec un Arduino Uno", "Environ 74 mA par pas (version 30 A)", "Assez pour distinguer « à l'arrêt » de « en marche », pas pour une mesure fine.")],
  materiel=["Un Arduino Uno ou Nano", "Un module ACS712 par machine (calibre 20 ou 30 A)", "Un module relais ou un relais statique adapté à l'aspirateur", "Un servomoteur par vanne (MG996R ou équivalent) et une alimentation 5 V séparée", "Des vannes à guillotine, imprimées en 3D ou du commerce"],
  cablage=[("ACS712 : VCC, GND", "5V, GND", "Alimentation du capteur"), ("ACS712 : OUT", "A0", "Image du courant de la machine"), ("Relais : IN", "D7", "Marche de l'aspirateur"), ("Servo de vanne : signal", "D9", "Ouverture et fermeture"), ("Servo : alimentation", "Alimentation 5 V séparée", "Masse commune avec l'Arduino")],
  cablage_tetes=("Élément", "Arduino", "Rôle"),
  etapes=[("Mesurer", "Téléverser le code de départ et noter la valeur affichée machine à l'arrêt, puis en marche."),
          ("Fixer le seuil", "Choisir un seuil entre les deux valeurs, avec de la marge."),
          ("Commander l'aspirateur", "Ajouter le relais, avec une temporisation de quelques secondes à l'arrêt pour vider les conduits."),
          ("Motoriser les vannes", "Un servo par vanne : ouvrir celle de la machine détectée, fermer les autres."),
          ("Étendre", "Un capteur par machine, puis un boîtier propre et un circuit imprimé (projet E2).")],
  code_titre="Code de départ : détecter le démarrage d'une machine",
  prog='''const int CAPTEUR = A0;
const int RELAIS  = 7;
const int SEUIL   = 15;        // à régler après vos mesures (machine à l'arrêt / en marche)

// Amplitude du signal sur 100 ms (5 périodes à 50 Hz)
int amplitude() {
  int mini = 1023, maxi = 0;
  unsigned long debut = millis();
  while (millis() - debut < 100) {
    int v = analogRead(CAPTEUR);
    if (v < mini) mini = v;
    if (v > maxi) maxi = v;
  }
  return maxi - mini;
}

void setup() {
  pinMode(RELAIS, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int a = amplitude();
  Serial.println(a);
  if (a > SEUIL) {
    digitalWrite(RELAIS, HIGH);      // la machine tourne : on aspire
  } else {
    delay(4000);                     // on laisse les conduits se vider
    if (amplitude() <= SEUIL) digitalWrite(RELAIS, LOW);
  }
}''',
  pieges=["<b>Le courant de démarrage de l'aspirateur :</b> il vaut plusieurs fois le courant normal. Un petit relais de carte finit par coller.",
          "<b>Un seuil réglé trop juste :</b> le bruit électrique de l'atelier suffit à déclencher. Garder de la marge.",
          "<b>Les servos alimentés par l'Arduino :</b> la carte redémarre à chaque mouvement. Alimentation séparée, masse commune."],
  liens=[('E3', "Même capteur de courant, mais pour compter l'énergie consommée par l'atelier."), ('E1', "La méthode de lecture de datasheet, appliquée à l'ACS712."), ('E4', "Variante : lancer l'aspiration à la voix."), ('3D', "Vannes à guillotine, supports de servos et raccords imprimés en 3D."), ('PLAN#vanne-guillotine-100', 'Le plan coté de la vanne à guillotine de 100 mm, avec les fichiers à imprimer.'), ('PLAN#support-servo-mg996r', 'Le plan coté du support de servomoteur MG996R.')],
  sources=[("Bob Clagett, I Like To Make Stuff, « How to Automate a Dust Collection System (Arduino) »", "https://iliketomakestuff.com/how-to-automate-a-dust-collection-system-arduino/"),
           ("Instructables, « Automatic Load (Vacuum) Switch With ACS712 and Arduino »", "https://www.instructables.com/Automatic-Load-Vacuum-Switch-With-ACS712-and-Ardui"),
           ("Make: Magazine, « Automate Your Workshop Dust Collection With An Arduino »", "https://makezine.com/article/workshop/automate-your-workshop-dust-collection-with-an-arduino/"),
           ("Allegro MicroSystems, fiche technique de l'ACS712", "https://www.allegromicro.com/en/products/sense/current-sensor-ics/integrated-current-sensors/acs712")],
  question="Dans votre atelier, quelle tâche répétitive mériterait d'être automatisée ?"),

 dict(
  code='M2', partie='meca', pole=1, slug='cnc-menuiserie-grbl', niveau='Avancé', duree='Plusieurs semaines',
  titre="Une petite CNC pour le bois", sous="Menuiserie numérique : Arduino, moteurs pas à pas et GRBL",
  carte="Le boîtier de commande d'une fraiseuse CNC : Arduino, pilotes de moteurs pas à pas et GRBL.",
  lede="Une fraiseuse à commande numérique découpe le bois au dixième de millimètre. Son cerveau peut être un simple Arduino Uno avec le logiciel libre GRBL. On construit ici la partie commande, et on comprend d'où vient la précision.",
  danger="Une fraise qui tourne à plusieurs milliers de tours par minute ne pardonne pas : lunettes, bouton d'arrêt d'urgence à portée de main, pièce bridée, et jamais les mains dans la zone de travail.",
  croquis=dict(blocs=[('G-code', 'trajectoire'), ('GRBL', 'Arduino'), ('Moteurs', 'pas à pas')], liens=['USB', 'impulsions'], note="pas par mm : la clé de la précision"),
  concept_titre="Le concept : le moteur pas à pas et la précision",
  concept=["Un <b>moteur pas à pas</b> ne tourne pas en continu : il avance par crans. Le modèle courant (NEMA 17 ou 23) fait <b>200 pas par tour</b>, soit 1,8° par pas. Son pilote peut diviser chaque pas en <b>micro-pas</b>, jusqu'à 16 avec un A4988.",
           "Une vis ou une courroie transforme la rotation en déplacement. Il reste à dire à GRBL combien d'impulsions envoyer pour avancer d'un millimètre : c'est le réglage le plus important de la machine."],
  image="Un escalier plutôt qu'une rampe : on sait toujours sur quelle marche on se trouve, sans avoir besoin de mesurer. C'est pour cela qu'une CNC simple n'a pas de capteur de position.",
  formule=("La formule à retenir", "Pas par mm = (pas par tour × micro-pas) ÷ avance par tour. Vis au pas de 8 mm : 200 × 16 ÷ 8 = 400 pas/mm. Courroie GT2, poulie de 20 dents (40 mm par tour) : 200 × 16 ÷ 40 = 80 pas/mm."),
  ds_nom="Pilote A4988 (Allegro MicroSystems)",
  ds_intro="Le petit module qui transforme les impulsions de l'Arduino en courant dans les bobines du moteur :",
  ds=[("Tension moteur", "8 à 35 V", "Une alimentation 12 ou 24 V convient."),
      ("Courant par bobine", "Jusqu'à 2 A, environ 1 A sans refroidissement", "Radiateur et ventilation obligatoires au-delà."),
      ("Micro-pas", "Pas entier, 1/2, 1/4, 1/8, 1/16", "Choisis par trois cavaliers (MS1, MS2, MS3)."),
      ("Limite de courant", "I = Vref ÷ (8 × Rs)", "Rs est la résistance de mesure du module : 0,1 Ω donne I = Vref × 1,25 ; 0,068 Ω donne I = Vref × 1,84."),
      ("Tension logique", "3 à 5,5 V", "Compatible Arduino (5 V) et ESP32 (3,3 V)."),
      ("Protections", "Surchauffe, court-circuit, sous-tension", "Ne protègent pas d'un moteur débranché sous tension.")],
  materiel=["Un Arduino Uno et une carte « CNC Shield V3 »", "Trois ou quatre pilotes A4988 (ou DRV8825) avec radiateurs", "Des moteurs pas à pas NEMA 17 ou 23 selon la taille de la machine", "Une alimentation 12 ou 24 V, un bouton d'arrêt d'urgence, des fins de course", "Le châssis : profilés, guidages, vis ou courroies (pièces imprimées en 3D possibles)"],
  cablage=[("Impulsions X, Y, Z", "D2, D3, D4", "Un pas par impulsion"), ("Sens X, Y, Z", "D5, D6, D7", "Sens de rotation"), ("Validation des pilotes", "D8", "Coupe le courant des moteurs"), ("Fins de course X, Y, Z", "D9, D10, D11", "Prise d'origine"), ("Alimentation moteurs", "Bornier 12 à 36 V de la carte", "Séparée de l'USB")],
  cablage_tetes=("Signal", "Arduino Uno (CNC Shield V3)", "Rôle"),
  etapes=[("Installer GRBL", "Téléverser GRBL dans l'Arduino Uno depuis l'IDE (bibliothèque et exemple fournis par le projet)."),
          ("Régler le courant", "Moteurs débranchés, régler la tension Vref de chaque pilote selon la formule et le courant nominal du moteur."),
          ("Câbler", "Moteurs, fins de course, arrêt d'urgence. Ne jamais brancher ni débrancher un moteur sous tension."),
          ("Configurer", "Dans un logiciel d'envoi (Universal Gcode Sender), régler $100, $101 et $102 (pas par mm), puis les vitesses et accélérations."),
          ("Étalonner", "Demander un déplacement de 100 mm, mesurer, corriger le réglage dans la même proportion."),
          ("Première pièce", "Dessiner une forme simple, générer le G-code, usiner d'abord « à vide », au-dessus de la pièce.")],
  code_titre="Réglages GRBL (à saisir dans la console)",
  prog='''$100=400      (axe X : pas par mm, vis au pas de 8 mm en 1/16)
$101=400      (axe Y)
$102=400      (axe Z)
$110=1500     (axe X : vitesse maximale, en mm/min)
$120=100      (axe X : accélération, en mm/s2)
$$            (afficher tous les réglages)
G91 G1 X100 F500   (test : avancer de 100 mm en X, puis mesurer)''',
  pieges=["<b>Débrancher un moteur sous tension :</b> le pilote est détruit. Toujours couper l'alimentation d'abord.",
          "<b>Des pas perdus :</b> vitesse ou accélération trop élevées, ou courant trop faible. Baisser d'abord l'accélération.",
          "<b>Un châssis trop souple :</b> la précision vient de la mécanique autant que de l'électronique. Rigidifier avant d'accélérer."],
  liens=[('E1', "Lire la fiche du pilote avant de régler le courant : la méthode du projet E1."), ('E2', "Courants forts, dissipation, découplage : les règles de routage d'une carte de puissance."), ('M3', "Le même raisonnement sur le couple des moteurs."), ('3D', "Supports de moteurs et chariots imprimés en 3D ; la CNC fabrique ensuite les boîtiers en bois des autres projets.")],
  sources=[("Dejan Nedelkovski, HowToMechatronics, « How To Make a CNC Control Box : GRBL CNC Motion Controller »", "https://howtomechatronics.com/cnc/how-to-make-a-cnc-control-box-complete-guide-grbl-cnc-motion-controller-htmcnc-2/"),
           ("Projet GRBL, documentation des réglages (wiki officiel)", "https://github.com/gnea/grbl/wiki/Grbl-v1.1-Configuration"),
           ("Pololu, « A4988 Stepper Motor Driver Carrier » (réglage du courant)", "https://www.pololu.com/product/1182"),
           ("Arrow, « Grbl : Inexpensive and Easy Machine Control with Arduino »", "https://www.arrow.com/research-and-events/articles/grbl-inexpensive-and-easy-machine-control-with-arduino")],
  question="Que fabriqueriez-vous en premier avec une CNC dans votre atelier ?"),

 dict(
  code='M3', partie='meca', pole=1, slug='bras-robot-smartphone', niveau='Intermédiaire', duree='Deux week-ends',
  titre="Le bras robot piloté au smartphone", sous="Robotique : degrés de liberté et couple",
  carte="Un bras à six servomoteurs, imprimé en 3D, commandé en Bluetooth, qui rejoue ses mouvements.",
  lede="Six servomoteurs, des pièces imprimées en 3D, un module Bluetooth : un bras robot qui obéit au téléphone et rejoue les mouvements qu'on lui a appris. Derrière le jouet, toute la mécanique d'un robot industriel.",
  croquis=dict(blocs=[('Téléphone', 'appli'), ('Arduino', 'HC-05'), ('6 servos', 'bras')], liens=['Bluetooth', 'PWM'], note="couple = force × bras de levier"),
  concept_titre="Le concept : degrés de liberté et couple",
  concept=["Chaque articulation motorisée ajoute un <b>degré de liberté</b>. Avec six, comme les robots industriels, la pince peut atteindre un point et s'y orienter librement. Ce bras en compte cinq, plus la pince.",
           "Chaque moteur doit vaincre un <b>couple</b> : le poids multiplié par la distance à l'articulation. Le moteur de l'épaule porte tout le bras à bout de bras de levier : il doit être bien plus fort que celui du poignet."],
  image="Porter un seau d'eau bras tendu ou coude plié : le seau pèse le même poids, mais l'épaule ne fait pas le même effort.",
  formule=("Le calcul à faire", "Couple = force × distance. Une charge de 100 g tenue à 25 cm de l'épaule : 0,1 kg × 25 cm = 2,5 kg·cm. Il faut y ajouter le poids du bras et de ses moteurs, puis une marge d'un facteur 2."),
  ds_nom="Servomoteur MG996R (TowerPro)",
  ds_intro="Le servo à pignons métalliques des trois premières articulations. Sa fiche courante indique :",
  ds=[("Tension", "4,8 à 7,2 V", "Une alimentation 5 ou 6 V dédiée."),
      ("Couple de blocage", "9,4 kg·cm à 4,8 V · 11 kg·cm à 6 V", "Le couple maximal, moteur bloqué : ne pas travailler à cette limite."),
      ("Vitesse", "0,17 s pour 60° (4,8 V)", "À vide ; plus lent en charge."),
      ("Courant", "0,5 à 0,9 A en mouvement, 2,5 A bloqué", "Six servos peuvent tirer plusieurs ampères ensemble."),
      ("Commande", "Impulsion de 1 à 2 ms toutes les 20 ms", "La largeur de l'impulsion fixe l'angle."),
      ("Masse", "55 g", "Chaque servo du poignet est une charge pour l'épaule.")],
  materiel=["Un Arduino Uno ou Nano et un module Bluetooth HC-05", "3 servos MG996R (base, épaule, coude) et 3 micro-servos SG90 (poignet et pince)", "Une alimentation 5 V capable de fournir plusieurs ampères", "Les pièces du bras, à imprimer en 3D (fichiers fournis par l'auteur)", "Un téléphone Android et l'application du tutoriel"],
  cablage=[("Servos : signal", "Six sorties numériques, par exemple D5 à D10", "Un fil de commande par servo"), ("Servos : + et −", "Alimentation 5 V externe", "Jamais le 5 V de l'Arduino"), ("Masses", "Reliées entre elles", "Référence commune indispensable"), ("HC-05 : TX", "Entrée RX logicielle de l'Arduino", "Réception des ordres"), ("HC-05 : RX", "Sortie TX logicielle, par un pont diviseur", "Le HC-05 travaille en 3,3 V")],
  cablage_tetes=("Élément", "Arduino", "Rôle"),
  etapes=[("Imprimer", "Imprimer les pièces du bras. Voir la rubrique impression 3D pour le choix de la matière et du remplissage."),
          ("Centrer les servos", "Avant le montage, placer chaque servo à 90° avec le code de départ, puis fixer les bras de servo."),
          ("Assembler", "De la base vers la pince, sans forcer : une articulation dure consomme du couple pour rien."),
          ("Câbler et alimenter", "Alimentation externe pour les servos, masses reliées. Tester un servo à la fois."),
          ("Piloter", "Installer l'application, appairer le HC-05, bouger chaque axe avec les curseurs."),
          ("Enregistrer", "Mémoriser une suite de positions et la faire rejouer en boucle.")],
  code_titre="Code de départ : centrer un servo et le déplacer en douceur",
  prog='''#include <Servo.h>

Servo epaule;
int position = 90;                 // position de départ : le milieu

void allerA(int cible) {           // déplacement progressif, sans à-coup
  while (position != cible) {
    position += (cible > position) ? 1 : -1;
    epaule.write(position);
    delay(15);
  }
}

void setup() {
  epaule.attach(6);
  epaule.write(position);          // centrer avant de monter le bras de servo
}

void loop() {
  allerA(120); delay(1000);
  allerA(60);  delay(1000);
}''',
  pieges=["<b>Alimenter les servos par l'Arduino :</b> la carte redémarre et le bras tremble. Alimentation séparée.",
          "<b>Des mouvements brusques :</b> ils arrachent les pignons et secouent le bras. Toujours des déplacements progressifs.",
          "<b>Un bras trop long :</b> doubler la longueur, c'est doubler le couple demandé à l'épaule."],
  liens=[('E2', "Une carte de commande propre, avec ses connecteurs de servos et son alimentation."), ('E4', "Commander le bras à la voix : « attrape », « repos »."), ('M2', "Le même raisonnement sur le couple, avec des moteurs pas à pas."), ('3D', "Toutes les pièces du bras s'impriment en 3D."), ('PLAN#support-servo-mg996r', 'Le plan coté du support de servomoteur MG996R, avec les fichiers à imprimer.')],
  sources=[("Dejan Nedelkovski, HowToMechatronics, « DIY Arduino Robot Arm with Smartphone Control »", "https://howtomechatronics.com/tutorials/arduino/diy-arduino-robot-arm-with-smartphone-control/"),
           ("Arduino, « Servo Motor Basics with Arduino » (bibliothèque Servo)", "https://docs.arduino.cc/learn/electronics/servo-motors/"),
           ("Circuit Cellar, « A 5-DOF Robotic Manipulator »", "https://circuitcellar.com/research-design-hub/projects/a-5-dof-robotic-manipulator/")],
  question="Si vous aviez un petit bras robot sur votre bureau, que lui feriez-vous faire ?"),

 dict(
  code='M4', partie='meca', pole=1, slug='balance-connectee', niveau='Débutant', duree='Une journée',
  titre="La balance connectée", sous="Outil du quotidien : mesurer une déformation invisible",
  carte="Une balance de précision à jauge de contrainte et ESP32, pour la cuisine, l'atelier ou les colis.",
  lede="Une balance ne mesure pas un poids : elle mesure la déformation, de quelques microns, d'un petit barreau de métal. Avec une cellule de charge, un amplificateur HX711 et un ESP32, on construit la sienne et on comprend la résistance des matériaux.",
  croquis=dict(blocs=[('Cellule', 'jauges'), ('HX711', '24 bits'), ('ESP32', 'poids')], liens=['mV', 'numérique'], note="le métal plie, la résistance change"),
  concept_titre="Le concept : la jauge de contrainte",
  concept=["Sous une charge, le barreau de la cellule fléchit très légèrement, et de façon proportionnelle à la charge tant qu'on reste dans le domaine élastique : c'est la <b>loi de Hooke</b>.",
           "Quatre <b>jauges de contrainte</b>, de fins fils résistifs collés sur le barreau, s'allongent ou se raccourcissent avec lui, et leur résistance change. Montées en <b>pont de Wheatstone</b>, elles donnent une tension minuscule, de l'ordre du millivolt, proportionnelle au poids. L'amplificateur HX711 la convertit en nombre."],
  image="Une règle en plastique posée au bord d'une table : plus on appuie au bout, plus elle plie, et elle revient quand on relâche. La balance mesure ce « pli ».",
  formule=("Le calcul à faire", "Cellule de 5 kg, sensibilité 1 mV/V, alimentée sous 5 V : 5 mV à pleine charge, soit 1 µV par gramme. D'où le besoin d'un convertisseur 24 bits."),
  ds_nom="HX711 (Avia Semiconductor)",
  ds_intro="Amplificateur et convertisseur conçu pour les balances. Les lignes utiles de sa fiche :",
  ds=[("Résolution", "24 bits", "Environ 16 millions de niveaux : de quoi lire des microvolts."),
      ("Gain", "128 ou 64 (voie A), 32 (voie B)", "Au gain 128, la pleine échelle vaut ±20 mV."),
      ("Cadence", "10 ou 80 mesures par seconde", "10 par seconde : mesure plus stable, à préférer pour une balance."),
      ("Alimentation", "2,6 à 5,5 V", "Fonctionne en 3,3 V avec un ESP32."),
      ("Liaison", "Deux fils : données (DOUT) et horloge (SCK)", "Ce n'est pas de l'I2C : n'importe quelles broches conviennent."),
      ("Filtrage", "Réjection du 50 et du 60 Hz à 10 mesures par seconde", "Le bruit du secteur est éliminé.")],
  materiel=["Une carte ESP32 (celle du projet E1 convient)", "Une cellule de charge à barreau de 1 à 5 kg et un module HX711", "Deux plateaux rigides et quatre vis (bois, acrylique ou impression 3D)", "Un objet de masse connue pour l'étalonnage (par exemple un paquet de 1 kg pesé en magasin)"],
  cablage=[("Fil rouge", "E+", "Alimentation du pont"), ("Fil noir", "E−", "Masse du pont"), ("Fil blanc", "A−", "Signal −"), ("Fil vert", "A+", "Signal +"), ("HX711 : VCC, GND", "3V3, GND de l'ESP32", "Alimentation"), ("HX711 : DT (DOUT)", "GPIO 16", "Données"), ("HX711 : SCK", "GPIO 4", "Horloge")],
  cablage_tetes=("Fil ou broche", "Se branche sur", "Rôle"),
  etapes=[("Monter la cellule", "La fixer en porte-à-faux entre les deux plateaux, flèche vers le bas, avec des entretoises pour qu'elle puisse fléchir."),
          ("Câbler", "Les quatre fils de la cellule sur le HX711, puis le HX711 sur l'ESP32. Vérifier les couleurs sur la fiche de votre cellule."),
          ("Étalonner", "Lire la valeur brute à vide, puis avec la masse connue. Le facteur d'étalonnage est l'écart divisé par la masse."),
          ("Mesurer", "Téléverser le code de départ avec votre facteur : le poids s'affiche en grammes."),
          ("Finir", "Ajouter un bouton de tare, un écran ou la page web du projet E1, puis un boîtier.")],
  code_titre="Code de départ : peser en grammes",
  prog='''#include "HX711.h"                 // bibliothèque « HX711 » de Bogdan Necula

const int DOUT = 16;
const int SCK_PIN = 4;
const float FACTEUR = 420.0;       // à remplacer par votre facteur d'étalonnage

HX711 balance;

void setup() {
  Serial.begin(115200);
  balance.begin(DOUT, SCK_PIN);
  balance.set_scale(FACTEUR);
  balance.tare();                  // zéro : plateau vide à la mise sous tension
}

void loop() {
  Serial.print(balance.get_units(10), 1);   // moyenne de 10 mesures
  Serial.println(" g");
  delay(500);
}''',
  pieges=["<b>La cellule posée à plat :</b> elle ne peut pas fléchir, la mesure reste nulle. Il faut un porte-à-faux et des entretoises.",
          "<b>Une mesure qui dérive :</b> la température et les fils qui bougent perturbent le pont. Fils courts, tare avant chaque pesée.",
          "<b>Dépasser la capacité :</b> au-delà de sa charge nominale, le barreau se déforme pour de bon et la cellule est perdue."],
  liens=[('E1', "Même ESP32 et même page web : afficher le poids sur le téléphone."), ('E2', "Une petite carte pour l'ESP32 et le HX711."), ('M3', "Le même raisonnement sur les efforts et les bras de levier."), ('3D', "Plateau, entretoises et boîtier imprimés en 3D."), ('PLAN#plateau-balance', 'Le plan coté du plateau de la balance, avec les fichiers STL et STEP.')],
  sources=[("Random Nerd Tutorials (Rui et Sara Santos), « ESP32 with Load Cell and HX711 Amplifier (Digital Scale) »", "https://randomnerdtutorials.com/esp32-load-cell-hx711/"),
           ("SparkFun, « Build a Smart IoT Scale »", "https://news.sparkfun.com/16146"),
           ("Bogdan Necula, bibliothèque Arduino HX711", "https://github.com/bogde/HX711"),
           ("Avia Semiconductor, fiche technique du HX711 (diffusée par SparkFun)", "https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf")],
  question="Qu'aimeriez-vous peser ou surveiller automatiquement : une ruche, une bouteille de gaz, un colis ?"),
]
