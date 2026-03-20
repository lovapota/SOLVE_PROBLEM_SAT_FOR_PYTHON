# Recuperate les données entrer par l'utilisateur
with open("data.txt", "r") as f:
    data_table = f.read().splitlines()  # Donne trier par clause
# capture tout les elements
every_ele = " ".join(data_table).split(" ")
int_every_ele = [int(i) for i in every_ele]
# Recuperate the element in problem without double
element_list = set(int_every_ele)
# Créer le tableau T(kxi)
nSAT = [i.split(" ") for i in data_table]
# Change the nSAT str in int
int_nSAT = []
for i in nSAT:
    a = []
    for j in i:
        a.append(int(j))
    int_nSAT.append(a)
    a = []

dict_nSAT = {}
for i in range(len(int_nSAT)):
    dict_nSAT[f"clause{i + 1}"] = int_nSAT[i]

# Result
# --------------------------------------------------------------------------------------
resultat = []  # Resultat du problème


# Traitement de donné
# --------------------------------------------------------------------------------------
# Determination de la longueur la plus petite des clauses
def det_weight_claus(data):
    val = 10000
    for i in data:
        if len(data[i]) < val:
            val = len(data[i])
    return val


# Determination les clauses avec le plus petit nombre de variables
def claus_small_var(data, long):
    mini_clause = {}
    for i in data:
        if len(data[i]) == long:
            mini_clause[i] = data[i]
    return mini_clause


# Le nombre de chaque element in the dictionnary
def num_dict(data):
    dict_num = {}
    for i in data:
        for x in data[i]:
            if dict_num.get(x) is not None:
                dict_num[x] += 1
            else:
                dict_num[x] = 1
    return dict_num


# Determination de l'element satisfait
def satis_elem(data):
    ele_sa = 0
    val_ele = 0
    for i in data:
        if data[i] > val_ele:
            val_ele = data[i]
            ele_sa = i
    return ele_sa


# Eliminate les clauses et element par rapport à element satisfait
def elimi_ele(data, ele):
    dict_new = {}
    for i in data:
        if ele in data[i]:
            continue
        elif -ele in data[i]:
            data[i].remove(-ele)
            dict_new[i] = data[i]
        else:
            dict_new[i] = data[i]
    return dict_new


# ------------------------------------------------------------------------------------------
# Developpeur du programme
def name_dev():
    print("Novokarin'i RANDRIAMBOLA Lova Fenosoa")


# S'il n'y a pas de solution
def no_resultat():
    print("Le probleme n'est pas satisfait")


test_term = True
# Lancement du programme
while dict_nSAT != {}:
    for i in dict_nSAT:
        if not dict_nSAT[i]:
            test_term = False
            no_resultat()
            name_dev()
            dict_nSAT = {}
            break
        else:
            num_clause_min = det_weight_claus(dict_nSAT)
            mini_table = claus_small_var(dict_nSAT, num_clause_min)
            value_element = num_dict(mini_table)
            value_ok = satis_elem(value_element)
            resultat.append(value_ok)
            dict_nSAT = elimi_ele(dict_nSAT, value_ok)
            break


# Ajout des autres reponse
def ajout_value():
    for i in element_list:
        if i in resultat or -i in resultat:
            continue
        else:
            resultat.append(i)


cout_first_result = len(resultat)

if test_term:
    ajout_value()
    if len(resultat) != cout_first_result:
        print("Misy valiny maromaro")
        print(f"Ny valiny anakiray dia: {resultat}")
    else:
        print(f"Ny valiny dia: {resultat}")
    name_dev()
