-- =====================================================================
-- TMK Performances — Bloc Assurance de personne (BNP CBA)
-- Mise à jour des paramètres — 06/12/2026 — script unique
-- À exécuter dans l'éditeur SQL du projet Supabase LMS (ibkvyjlglwufxvzxnysa).
-- Rejouable sans effet de bord.
-- =====================================================================
begin;

-- 1. IJ AT/MP maximale à partir du 29e jour, accidents survenus depuis le 01/11/2026.
--    La base porte 86,89 € ; le montant officiel est 86,90 € (80 % × 108,62 €),
--    décret n° 2026-909 du 30/09/2026 (Code du travail numérique, service-public.fr).
update public.parametres_prevoyance
   set valeur = 86.90,
       source = 'Décret n° 2026-909 du 30/09/2026 — 80 % × 108,62 € (code.travail.gouv.fr, 01/11/2026)',
       updated_at = now()
 where cle = 'at_ij_max_29_reforme'
   and valeur <> 86.90;

-- Contrôle : doit renvoyer 86.90
select cle, valeur, date_effet from public.parametres_prevoyance where cle = 'at_ij_max_29_reforme';

commit;

-- ---------------------------------------------------------------------
-- À PRÉVOIR (ne pas exécuter avant la date) — 1er janvier 2027
-- Le SMIC est passé à 12,51 € le 01/12/2026. Pour les arrêts maladie
-- prescrits à partir du 01/01/2027, le plafond de 1,4 SMIC devient
-- 2 656,29 € et l'IJ maladie maximale 43,67 € (au lieu de 42,97 €).
-- Le groupe BNP CBA est en formation jusqu'au 05/02/2027 : à mettre à
-- jour le 01/01/2027 via le circuit de veille.
--
-- update public.parametres_prevoyance set valeur = 2656.29, date_effet = '2027-01-01', updated_at = now() where cle = 'ij_mal_plafond_salaire';
-- update public.parametres_prevoyance set valeur = 43.67,   date_effet = '2027-01-01', updated_at = now() where cle = 'ij_mal_montant_max';
-- ---------------------------------------------------------------------
