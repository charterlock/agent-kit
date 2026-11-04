# Test lent, instable, à cinq assertions — diagnostic et correction test-first

## Diagnostic préalable (arbre de décision §2)

Le test ressemble à ceci :

```python
def test_invoice():
    svc = InvoiceService()              # construit son propre client HTTP + son horloge
    inv = svc.create(order_id=42)
    time.sleep(2)                       # « on attend que le worker ait fini »
    assert inv.total == 60.0
    assert inv.currency == "EUR"
    assert inv.status == "ISSUED"
    assert inv.lines[0].tax == 12.0
    assert svc.audit_log_written()      # lit un singleton global
```

| Symptôme | Cause réelle | Signal §6 |
|---|---|---|
| Lent (~2 s + réseau) | `sleep(2)`, vrai client HTTP, objet construit de zéro à chaque test | « Une ressource coûteuse est globale » → passer la ressource en paramètre |
| Échoue parfois | `datetime.now()` interne (le taux change au 1ᵉʳ janvier), ordre de `lines` non garanti, worker réveillé par un `sleep` (course), singleton d'audit mutable partagé entre tests | « Le test passe parfois » → non déterministe, **ne pas tolérer** ; « échoue selon l'ordre d'exécution » → test coupling |
| Cinq assertions | Cinq faits, dont **trois comportements distincts** (calcul du total, résolution de la devise, cycle de vie `status`) plus un effet de bord (audit) | « Le test casse plusieurs choses à la fois » → Child Test, isoler |

Je tombe donc sur **deux** branches de l'arbre à la fois : « le test est trop gros » (Child Test) et « le test dépend du hasard/temps » (le rendre déterministe). L'ordre entre les deux n'est pas libre : les règles dures 6 et 7 disent qu'un test non déterministe **n'est pas un test** (« un test qui passe parfois est pire qu'aucun test »). Tant que le rouge est aléatoire, je ne sais pas s'il m'informe. **Le déterminisme passe donc avant le découpage.**

## 0. Ce qui n'est pas un cycle TDD, et que je déclare

Je ne peux pas obtenir de barre rouge fiable sur un test aléatoire : un rouge obtenu maintenant ne prouve rien. Premier geste, donc, **hors cycle Rouge/Vert** : refactorer la *fixture* du test, sans toucher au code de modèle.

- Horloge injectée (`clock=lambda: FIXED_INSTANT`) au lieu de `datetime.now()` interne.
- Client HTTP remplacé par un double en mémoire, **passé au constructeur** (pas de singleton).
- `time.sleep(2)` supprimé : le service expose un point d'attente explicite (`create()` devient synchrone, ou renvoie un handle qu'on `await`). Attendre n'est pas une assertion.
- Tri explicite des lignes, ou assertion sur un ensemble ordonné par la production.

Si, après ce seul geste, le test passe 100 fois de suite **et** en ordre inversé dans la suite complète, c'est déjà la preuve que l'instabilité venait bien de l'horloge/du global, pas du hasard. Le test est maintenant *éligible* à TDD ; il reste gros et lent, mais il est honnête.

## 1. Le test choisi, et pourquoi c'est le prochain pas

Test List avant de commencer (les cinq faits, leur version nulle, plus les refactorings prévus) :

1. total HT → TTC avec taux daté *(le défaut signalé : c'est là que se cache le `now()`)*
2. devise résolue depuis la commande
3. taxe par ligne
4. `status = ISSUED` à la création
5. une écriture d'audit émise, observable via le port injecté

**Prochain pas : le n°1.** Critère du One Step Test : il m'apprend quelque chose (il exhibe la dépendance au temps, cause du caractère « parfois faux ») et j'ai la confiance de le faire passer. Les autres sont mécaniques ; commencer par eux serait du temps perdu.

Choisi aussi parce qu'il est le **Regression Test** du §8 : « le plus petit test qui échoue » prouve le défaut avant de le corriger.

## 2. Le test, assertion d'abord

```python
def test_total_uses_the_rate_in_force_on_the_invoice_date():
    # assertion d'abord : le calcul est visible, pas de constante magique
    assert total_ttc(
        [Line(100, "books"), Line(200, "wine")],
        on=date(2024, 1, 15),
    ) == 100 * 1.055 + 200 * 1.20
```

Assertion d'abord (§3.1) : j'écris `345.5` sous forme de son calcul. Données minimales : deux lignes suffisent, et les deux taux diffèrent — c'est la seule différence qui compte. Nom = comportement observable. Une seule assertion, un seul concept.

## 3. Le rouge, et sa raison exacte

```
AssertionError: assert 340.0 == 345.5
```

`340.0`, c'est `100*1.20 + 200*1.20` : le code a appliqué le taux **du jour**, pas celui de la date de facture. Le rouge n'est pas « le test est mal écrit » ni « il manque une dépendance » — c'est exactement la dépendance temporelle qui rendait le gros test instable. Le défaut est prouvé, pas supposé.

(Avant de passer au vert : vérifier que ce test échoue **pour cette raison** et non par `TypeError` sur `on=` — sinon je corrige la signature d'abord et je relance.)

## 4. L'implémentation et la stratégie

**Obvious Implementation** : le changement est court et sûr — faire descendre la date jusqu'au calcul du taux.

```python
def total_ttc(lines, on):
    return sum(l.amount * (1 + vat_rate(l.category, on)) for l in lines)
```

`vat_rate` reçoit `on` au lieu d'appeler `date.today()`. Obvious est la seconde vitesse : si un rouge me surprend ici, je rétrograde en Fake It (un taux constant, puis la table datée).

Ensuite, un pas par test, dans l'ordre de la liste, chacun rouge d'abord :

```python
def test_currency_comes_from_the_order():
    assert invoice_for(Order(currency="EUR")).currency == "EUR"

def test_tax_is_computed_per_line():
    assert tax_of(Line(100, "books"), on=JAN_2024) == 100 * 0.055

def test_status_is_issued_on_creation():
    assert invoice_for(order).status == "ISSUED"

def test_creation_emits_one_audit_entry():
    assert audit.drain() == [AuditEntry(order_id=42, action="ISSUED")]
```

Le dernier remplace `svc.audit_log_written()` (lecture d'un global) par une assertion sur un **port injecté** : `assertTrue` sur un booléen ne pouvait pas échouer de façon instructive (§9, « le test ne peut échouer »).

**Sur la lenteur** — ce qu'on double et ce qu'on ne double pas (§7) :

- horloge, dépôt interne, journal d'audit : ce sont **nos** ressources → Mock Object / fake en mémoire, passés en paramètre.
- SDK du prestataire de paiement : tiers, on ne le simule pas → il reste derrière une interface mince `PaymentGateway`, et c'est l'interface qu'on remplace. Un test de contrat, marqué lent, vérifie que le fake se comporte comme l'adaptateur réel (le double doit être testé aussi). Ce test-là ne tourne pas à chaque pas.

## 5. Duplication restante, et le refactoring qui l'élimine

- La fixture (instant figé, double HTTP, fabrique de `Order`) est répétée dans cinq tests → extraite dans une fixture ; les tests restent lisibles parce que chaque test ne montre que ce qui le distingue.
- `date(2024, 1, 15)` apparaît partout → **constante nommée** `JAN_2024` (constante nommée, pas valeur magique).
- Le calcul `100 * 1.055 + 200 * 1.20` n'est **pas** factorisé dans un helper : dans un test, dupliquer le calcul attendu est la façon de voir la donnée ; le masquer derrière `expected_total()` recréerait la duplication test/code que le §5 demande d'éliminer.
- Pas de duplication entre les cinq tests : chacun a un déclencheur et une assertion différents.

## 6. État du vert

- Les cinq tests enfants passent, chacun en isolation **et** dans la suite, en ordre direct et inversé, sur deux exécutions consécutives.
- Chaque enfant a été vu rouge pour la raison qui le concerne (casser volontairement le calcul de taxe ne doit faire tomber **que** `test_tax_is_computed_per_line`) — c'est la ligne §9 « échoue-t-il pour cette raison ? ».
- Durée : le gros test passait de ~2 s à quelques millisecondes sur les cinq enfants cumulés ; le seul test lent restant est le test de contrat du `PaymentGateway`, hors boucle interne.
- Le gros `test_invoice()` est **supprimé** seulement maintenant, quand ses cinq faits sont couverts. Confiance perdue, nommée : plus aucun test ne vérifie que les cinq effets sont produits *par le même appel à `create()`*. C'est une confiance réelle mais faible ; si elle compte, elle devient un sixième test (`test_create_produces_total_currency_status_and_audit_together`), petit et déterministe, pas un retour au test fourre-tout.
- Restent dans la liste : le test de contrat du gateway, et la vérification du `status` sur une facture annulée (version nulle du cycle de vie), pas encore écrite.
- Check-in : en équipe, Clean Check-in (tout vert) ; en solo, le prochain test de la liste peut rester rouge (Broken Test).

## Ce que je refuse

- Ajouter `@retry`, `pytest.mark.flaky`, `--lf`, ou allonger le `sleep` : c'est tolérer un test qui passe parfois (règle 7) en le déguisant en test qui passe.
- Élargir la tolérance (`abs(total - 60) < 1`) pour faire taire le rouge (règle 5, assertion affaiblie).
- Commenter l'assertion d'audit « parce qu'elle est instable » : elle n'était pas instable, elle lisait un global.
- Découper les cinq assertions en cinq tests **avant** d'avoir rendu la fixture déterministe : on aurait cinq tests instables au lieu d'un.
- Toucher au code de modèle pendant un rouge incompris (règle 3) : ici le rouge est compris, daté et reproduit à volonté — la condition est remplie.
- Prétendre que ce nettoyage prouve la correction du service : il prouve que cinq comportements sont sensibles à une régression précise, rien de plus (TDD est un attracteur, pas une garantie).

**Limite déclarée** : la course dans le worker (`time.sleep(2)`) ne se corrige pas par un test ; la remplacer par une attente explicite est un choix de design du service, pas un cycle TDD. Si le service ne peut pas exposer de point d'attente, je le dis : ce comportement n'est pas testable en l'état, et je ne fais pas semblant de le couvrir.
