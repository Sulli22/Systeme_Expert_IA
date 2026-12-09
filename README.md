# Système expert
**Réalisé par :**  Sullivan Driant - Nathan Liczkowski
L'objectif de ce projet était de réaliser un moteur 0+. Nous l'avons réalisé en Python.

## Installation
Nous n'utilisons pas de bibliothèques particulières. Il vous suffit d'avoir Python d'installé.


## Format des règles
Pour que le moteur fonctionne correctement, il est nécessaire que les règles soient dans un format spécifique.
`Ri : SI condition ALORS conséquence`
Si plusieurs conditions sont nécessaires, il faut les séparer par un `ET`.
De plus, il faut que chaque prémisse soit de la forme : `attribut opérateur valeur`
Les opérateurs acceptés sont `=, !=, <, >, <=, >=`.
La conséquence est de la même forme que les faits qui seront dans notre base de faits. C'est-à-dire `attribut = valeur`.

Il est également possible de réaliser des paquets. Pour ce faire, il suffit de noter `PAQUET` en début de ligne. La ligne sera ensuite comptée comme étant le nom du paquet peu importe ce qui est indiqué après. Toute règle apparaissant après cette ligne sera considérée comme faisant partie du paquet. Le paquet se termine lorsqu'un nouveau paquet est capté ou que le document est fini.



## Utilisation
L'utilisation de notre moteur se fait assez simplement. Afin d'avoir les spécifications sur les fichiers nécessaires pour la base de faits, les règles, le chaînage, l'utilisation de paquets, l'utilisation d'une optimisation, l'affichage de traces, il suffit d'appeler la méthode `lancer()`. Celle-ci réalise toutes les demandes. Par la suite, elle appelle la méthode `charger_regles(nom_fichier)` nous permettant de récupérer les règles du fichier selon si on utilise des paquets ou non. Ensuite, il y aura la création d'une instance de `BaseFaits` qui prendra dans son constructeur le nom du fichier de la base de faits permettant de le lire et récupérer les faits.
Enfin, nous appelons la méthode de chaînage correspondante prenant en compte les demandes de l'utilisateur. Nous pouvons retrouver les différents chaînages dans le fichier `strategies.py`. On y retrouve le chaînage avant et le chaînage arrière ainsi que ces chaînages utilisant les paquets.