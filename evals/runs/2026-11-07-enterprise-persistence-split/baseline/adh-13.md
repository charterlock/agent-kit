Je ne suivrais pas la proposition telle quelle. Le problème à régler est réel (un enregistrement qui écrase silencieusement l'autre), mais un verrou pessimiste sur chaque entité est disproportionné pour ce cas.

**Ma recommandation : verrouillage optimiste sur l'agrégat `Order`.**

- Ajouter une colonne `version` (ou `updated_at` / un token de concurrence) sur `Order`.
- À la lecture, le client récupère la version. À la sauvegarde, on fait `UPDATE orders SET ..., version = version + 1 WHERE id = ? AND version = ?`. Si aucune ligne n'est modifiée, c'est un conflit : on lève une exception explicite au lieu d'écraser.
- Comme `Order` possède ses `OrderLine` et qu'on les modifie toujours en bloc, la version de la racine suffit. Pas besoin de versionner chaque ligne : elles sont réécrites avec la commande, donc protégées par la même vérification.
- Côté UI, en cas de conflit, on affiche un message du type « cette commande a été modifiée par un autre utilisateur », on recharge et l'utilisateur réapplique ses changements (ou on propose un diff si c'est souhaitable).

**Pourquoi pas le pessimiste partout :**

- **Conflits rares** (quelques par mois) : on paierait en permanence un coût de verrouillage pour un cas exceptionnel.
- **Verrous sur chaque ligne** : beaucoup de verrous à acquérir, risque de deadlock si deux transactions prennent les lignes dans un ordre différent, et une maintenance plus lourde.
- **Durée des verrous** : si un clerk ouvre la commande à l'écran et garde le verrou pendant qu'il réfléchit ou qu'il est en pause, les autres sont bloqués. Un verrou pessimiste ne tient bien que sur une transaction courte, pas sur une session d'édition.
- Le besoin réel est « ne pas écraser sans le savoir », et l'optimiste répond exactement à ça.

**Quand envisager le pessimiste quand même :** si les conflits deviennent fréquents, ou si une modification doit être strictement exclusive (ex. un traitement qui ne doit pas être interrompu). Dans ce cas, je poserais le verrou uniquement sur la racine `Order` (`SELECT ... FOR UPDATE` sur la commande, pas sur les lignes), et seulement pendant la transaction de sauvegarde, pas pendant l'édition.

**En résumé :** colonne de version sur `Order`, vérification à l'écriture, erreur de conflit claire pour l'utilisateur. C'est simple, couvre le problème du « dernier qui sauvegarde gagne silencieusement », et ça n'impose aucun verrou aux clerks qui ne se marchent pas dessus.
