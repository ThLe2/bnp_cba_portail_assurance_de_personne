-- =====================================================================
-- TMK Performances — Bloc Assurance de personne (BNP CBA)
-- Mise à jour des paramètres et suivi des books formateur — 06/12/2026 — script unique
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

-- 2. Valeurs « dans le document » des books formateur (page « Corrigés à jour »).
--    Tant qu'une ligne n'existe pas ici, la page garde la valeur relevée dans le book
--    le 06/12/2026. Quand un book est corrigé, l'administrateur enregistre la nouvelle
--    valeur depuis la console admin du LMS (onglet « Books formateur ») : plus de script.
--    Lecture publique (comme les tables parametres_*), écriture par la seule fonction
--    ci-dessous, réservée au rôle admin de lms.formateurs.
create table if not exists public.books_valeurs (
  cle       text primary key,
  module    text not null,
  document  text not null,
  donnee    text not null,
  valeur    numeric not null,
  maj_le    timestamptz not null default now(),
  maj_par   text
);
comment on table public.books_valeurs is
  'Montants écrits dans les books formateur, comparés aux paramètres par les pages « Corrigés à jour » des portails formateur.';

alter table public.books_valeurs enable row level security;
drop policy if exists books_valeurs_lecture on public.books_valeurs;
create policy books_valeurs_lecture on public.books_valeurs for select to anon, authenticated using (true);
revoke all on public.books_valeurs from anon, authenticated;
grant select on public.books_valeurs to anon, authenticated;

create or replace function public.books_valeur_enregistrer(p_cle text, p_valeur numeric,
                                                           p_module text, p_document text, p_donnee text)
returns public.books_valeurs
language plpgsql security definer
set search_path = public, lms, pg_temp
as $$
declare v_par text; r public.books_valeurs;
begin
  select coalesce(nullif(trim(coalesce(f.prenom,'') || ' ' || coalesce(f.nom,'')), ''), f.email) into v_par
    from lms.formateurs f where f.user_id = auth.uid() and f.actif and f.role = 'admin';
  if v_par is null then
    raise exception 'Réservé à l''administrateur du LMS.' using errcode = '42501';
  end if;
  if p_valeur is null then raise exception 'Valeur manquante.'; end if;
  if length(trim(coalesce(p_cle, ''))) < 5 then raise exception 'Clé invalide.'; end if;
  insert into public.books_valeurs (cle, module, document, donnee, valeur, maj_le, maj_par)
  values (p_cle, p_module, p_document, p_donnee, p_valeur, now(), v_par)
  on conflict (cle) do update
     set valeur = excluded.valeur, module = excluded.module, document = excluded.document,
         donnee = excluded.donnee, maj_le = now(), maj_par = v_par
  returning * into r;
  return r;
end $$;
revoke all on function public.books_valeur_enregistrer(text, numeric, text, text, text) from public, anon;
grant execute on function public.books_valeur_enregistrer(text, numeric, text, text, text) to authenticated;

-- Contrôle : la table existe et se lit (0 ligne au départ).
select count(*) as books_valeurs_lignes from public.books_valeurs;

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
