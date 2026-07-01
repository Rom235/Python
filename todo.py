print('=============================== \n'
       'Bienvenue !\n'
       'Dans ma To-Do List !\n'
       '===============================')

print( '1. Ajouter une tâche\n'
       '2. Voir les tâches\n'
       '3. Quitter\n')
choix = input('Votre choix : ')
print('Vous avez choisi l\'option', choix)

if choix == '1':
    print('Vous avez choisi d\'ajouter une tâche.')
elif choix == '2':
    print('Vous avez choisi de voir les tâches.')
elif choix == '3':
    print('Vous avez choisi de quitter.')
