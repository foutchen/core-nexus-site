# -*- coding: utf-8 -*-
"""Dossier de plans A3 montré sur le site, en images seulement (aucun PDF, aucun lien vers un fichier).
Source : Claustra_dossier_A3_indice-D.pdf (projet « Maison R+2 »), pages à 150 points par pouce : assets/planches/<repère>.webp et <repère>-640.webp."""
INDICE = 'D'
GROUPES = [
 ("Présentation", "Overview", [
  ('00', "Couverture", "Cover"), ('PG-01', "Page de garde", "Title sheet"), ('SO-01', "Sommaire", "Contents"),
  ('DE-01', "Descriptif du projet", "Project description"), ('DE-02', "Programme et surfaces", "Brief and floor areas"),
  ('DE-03', "Livrables d'une étude complète", "Deliverables of a full study"), ('DE-04', "Planning et rôle de chacun", "Stages and who does what"),
  ('DE-05', "Rôle des corps de métier par étape", "Role of each trade by stage")]),
 ("Situation et terrain", "Site", [
  ('SI-01', "Plan de situation", "Location plan"), ('SI-02', "Plan de masse", "Site plan"), ('SI-03', "Implantation et terrassement", "Setting out and earthworks")]),
 ("Architecture", "Architecture", [
  ('AR-01', "Plan du rez-de-chaussée", "Ground floor plan"), ('AR-02', "Plan du premier étage", "First floor plan"), ('AR-03', "Plan du deuxième étage", "Second floor plan"),
  ('AR-04', "Plan de toiture", "Roof plan"), ('AR-05', "Coupe A-A sur le séjour et la cuisine", "Section A-A through the living room and kitchen"), ('AR-06', "Coupe B-B sur l'escalier", "Section B-B through the staircase"),
  ('AR-07', "Façade sud, sur la rue", "South elevation, street side"), ('AR-08', "Façade nord, sur la cour", "North elevation, yard side"), ('AR-09', "Façades est et ouest", "East and west elevations"),
  ('AR-10', "Aménagement et mobilier", "Layout and furniture"), ('AR-11', "Circulations et sécurité incendie", "Circulation and fire safety"), ('AR-12', "Carnet des menuiseries", "Door and window schedule"),
  ('AR-13', "Sols, murs et plafonds", "Floors, walls and ceilings"), ('AR-14', "Pièces d'eau", "Bathrooms")]),
 ("Structure", "Structure", [
  ('ST-01', "Plan de fondations", "Foundation plan"), ('ST-02', "Plan de coffrage des planchers", "Floor formwork plan"), ('ST-03', "Ferraillage de la poutre P2", "Reinforcement of beam P2"),
  ('ST-04', "Ferraillage du poteau D2", "Reinforcement of column D2"), ('ST-05', "Ferraillage de la semelle D2", "Reinforcement of footing D2"), ('ST-06', "Ferraillage de l'escalier", "Reinforcement of the staircase")]),
 ("Eau, air et électricité", "Water, air and electricity", [
  ('PL-01', "Eau froide et eau chaude", "Cold and hot water"), ('PL-02', "Évacuations", "Drainage"), ('PL-03', "Réseaux extérieurs, bâche et fosse", "External services, water tank and septic tank"),
  ('CV-01', "Climatisation et ventilation", "Air conditioning and ventilation"), ('EL-01', "Éclairage", "Lighting"), ('EL-02', "Prises et appareils", "Sockets and appliances"), ('EL-03', "Schéma du tableau électrique", "Distribution board diagram")]),
 ("Perspectives", "3D views", [
  ('PE-01', "Vue depuis la rue", "View from the street"), ('PE-02', "Vue de nuit", "Night view"), ('PE-03', "Cuisine", "Kitchen"), ('PE-04', "Séjour et repas", "Living and dining")]),
 ("Notes de calcul et métré", "Calculation notes and quantities", [
  ('NC-01', "Note de calcul, structure", "Calculation note, structure"), ('NC-02', "Note de calcul, plomberie", "Calculation note, plumbing"), ('NC-03', "Note de calcul, climatisation et ventilation", "Calculation note, air conditioning and ventilation"),
  ('NC-04', "Note de calcul, électricité et éclairage", "Calculation note, electricity and lighting"), ('NC-05', "Note de calcul, soleil et ombres", "Calculation note, sun and shade"), ('ME-01', "Métré des ouvrages principaux", "Quantities of the main works")]),
]
