from flask import Flask ,render_template,request,redirect,session
import db
from flask_session import Session
import sys
import sqlalchemy
app=Flask(__name__)

# Configuration  de la session 
app.config["SESSION_PERMANENT"] = False     
app.config["SESSION_TYPE"] = "filesystem"
Session(app)
####################################




@app.route("/", methods=["GET", "POST"])

@app.route("/inscription",methods=["POST","GET"])
def afficher3():
    page_name="mon formulaire"
    
    if request.method=='POST':

        data = {
            "Nominscription": request.form.get("nom").strip(),
            "Prenominscription": request.form.get("prenoms").strip(),
            "Emailinscription": request.form.get("email").strip(),
            "Specialiteinscription": request.form.get("specialite").strip(),
            "Mot_de_passeinscription": request.form.get("mot_de_passe").strip(),
            "Confirme_motinscription": request.form.get("confirmation").strip()
        }


        print(">>> Données reçues :", data)

         # Vérification que les mots de passe correspondent
        if data["Mot_de_passeinscription"] != data["Confirme_motinscription"]:
            message = "❌ Les mots de passe ne correspondent pas."
        else:
            if db.insertiondonnes(db.inscription,data) =="OK" :
                return render_template("accueil.html",var="OK"  )
            else:
                return render_template("dbresponse.html",var="NOK", message="❌ Erreur lors de l'inscription")


    return render_template("inscription.html", page_name=page_name)
      


@app.route("/connexion", methods=["GET", "POST"])
def connexion():
    page_name = "Connexion"
    
    if request.method == 'POST':
        data = {
            "Emailinscription": request.form.get("email", "").strip(),
            "Mot_de_passeinscription": request.form.get("mot_de_passe", "").strip()
        }
        print(">>> Données de connexion reçues :", data)
        
        # Vérification dans la base de données
        resultat = db.verifier_connexion(data["Emailinscription"], data["Mot_de_passeinscription"])
        
        if resultat == "OK":
            return render_template("accueil.html", var="OK")
        else:
            return render_template("dbresponse.html", var="NOK", message=" ❌ Email ou mot de passe incorrect")
    
    return render_template("connexion.html", page_name=page_name)

@app.route("/accueil")
def accueil():
    return render_template("accueil.html")


if __name__ == "__main__":
    app.run(debug=True)

