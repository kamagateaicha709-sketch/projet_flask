from sqlalchemy import create_engine,MetaData ,URL,Table,insert
import os 
from dotenv import load_dotenv

#changement des variables d'environnement
load_dotenv()

chaine_connexion= URL.create(
    drivername="mariadb+mariadbconnector",
    username="root",
    password="",
    host="localhost",
    database="app_flask",
    port=3306
)

#format URL
#dialect+driver://username:password@host:port/database

metadonee=MetaData()
#creation du moteur de connexion de la base
db_engine=create_engine(chaine_connexion)

inscription=Table('inscription',metadonee,autoload_with=db_engine)

print(chaine_connexion)
print(inscription.c._all_columns)

def insertiondonnes(table,data):
    requete=table.insert().values(
    Nom=data["Nominscription"],
    Prenom=data["Prenominscription"],
    Email=data["Emailinscription"],
    Specialite=data["Specialiteinscription"],
    Mot_de_passe=data["Mot_de_passeinscription"],
    Confirme_mot=data["Confirme_motinscription"]
    )
    with db_engine.connect() as maconnexion:
        maconnexion.execute(requete)
        maconnexion.commit()
    return "OK"



def verifier_connexion(email, mot_de_passe):
    try:
        # Requête de sélection avec SQLAlchemy
        requete = inscription.select().where(
            (inscription.c.Email == email) & 
            (inscription.c.Mot_de_passe == mot_de_passe)
        )
        
        with db_engine.connect() as maconnexion:
            result = maconnexion.execute(requete)
            utilisateur = result.fetchone()
            
            if utilisateur:
                print(f"✅ Utilisateur trouvé : {utilisateur}")
                return "OK"
            else:
                print("❌ Aucun utilisateur trouvé avec ces identifiants")
                return "NOK"
                
    except Exception as e:
        print(f"❌ Erreur : {e}")
        return "NOK"



