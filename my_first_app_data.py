#CODE SOURCE APPLICATION DE GESTION DE DONNEES 


#IMPORTATION DES BIBLIOTHEQUES UTILES A NOTRE APPLICATION
import streamlit as st
import pandas as pd
from bs4 import BeautifulSoup as bs
from requests import get
import base64
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
import streamlit.components.v1 as components


#Insertion d'une image à l'entete
st.image("data/data.jpg", width=100)
#Insertion du titre de notre applicationo
st.title("DATA SOLUTIONS APPLICATION")

st.markdown("""
Bienvenue sur notre plateforme web spécialisé dans la Data. Cette plateforme permet de scrapper les données sur plusieurs pages du site web https://dakar-auto.com
* **Source de données:** [Dakar-Auto]
* url 1 : https://dakar-auto.com/senegal/voitures-4
* url 2 : https://dakar-auto.com/senegal/motos-and-scooters-3
* url 3 : https://dakar-auto.com/senegal/location-de-voitures-19
).
""")


# Fonction du Background 
def add_bg_from_local(image_file):
    with open(image_file, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read())
    st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url(data:image/{"jpg"};base64,{encoded_string.decode()});
        background-size: cover
    }}
    </style>
    """,
    unsafe_allow_html=True
    )

# Feuille de style appliqué au bouton
st.markdown('''<style> .stButton>button {
    font-size: 15px;
    height: 3em;
    width: 28em;
    background-color: ;
}</style>''', unsafe_allow_html=True)


# Web scraping des 03 urls Dakar-auto
@st.cache_data

def convert_df(df):
    
    return df.to_csv().encode('utf-8')


def load(dataframe, title, key, key1) :
    # Créer 3 colonnes avec celle du milieu plus large
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button(title, key1):
            st.subheader('Tableau affichage des données')
            st.write('Total données: ' + str(dataframe.shape[0]) + ' lignes et ' + str(dataframe.shape[1]) + ' colonnes.')
            st.dataframe(dataframe)

            csv = convert_df(dataframe)

            st.download_button(
                label="Télécharger Données en CSV",
                data=csv,
                file_name='Data.csv',
                mime='text/csv',
                key = key)


def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

#_________________________________________________________________________________

# Fonction pour web scrapping voiture url 1 : https://dakar-auto.com/senegal/voitures-4
def load_voiture_data(mul_page):
    # creation dataframe vide df
    df = pd.DataFrame()
    # 
    for p in range(1, int(mul_page)+1): 
        url = f'https://dakar-auto.com/senegal/voitures-4?&page={p}'
      
        res = get(url)
        
        soup = bs(res.text , 'html.parser')
        # recuperation de tous les containers
        containers = soup.find_all('div', class_ = 'listings-cards__list-item mb-md-3 mb-3')
        # scrape des données de tous les containers
        data = []
        for container in containers: 
            try:
                
                gen_inf = container.find('h2', class_ ='listing-card__header__title mb-md-2 mb-0').text.strip().split()
                # Marque
                marque = gen_inf[0]
                # Modele
                modele = ' '.join( gen_inf[1: len(gen_inf) - 1])
                # Annee
                annee = gen_inf[-1]
                prix = container.find('h3', class_ = 'listing-card__header__price font-weight-bold text-uppercase mb-0').text
                prix = prix.strip().replace('\u202f', '').replace(' F CFA', '')

                # Scrappons  le kilometrage, boite de vitesse, carburant
                gen_inf2 = container.find_all('li', class_  = 'listing-card__attribute list-inline-item')
                # kilometrage
                kilometrage = gen_inf2[1].text.strip().replace(' km', '')
                # boite vitesse
                boite_vitesse = gen_inf2[2].text.strip()
                # carburant
                carburant= gen_inf2[3].text.strip()
                
                dic = {'marque': marque, 
                      'modele': modele, 
                      'annee':annee, 
                      'prix':prix,
                      'kilometrage':kilometrage, 
                      'boite_vitesse': boite_vitesse, 
                      'carburant':carburant}
                data.append(dic)
            except: 
                pass
        
        DF = pd.DataFrame(data)
        df= pd.concat([df, DF], axis =0).reset_index(drop = True) 
    return df   

def load_scooter_data(mul_page):
    # 
    df=pd.DataFrame()
    # 
    for page in range (1,int(mul_page)+1):
        url=f'https://dakar-auto.com/senegal/motos-and-scooters-3?&page={page}'
      
        res=get(url)
        soup=bs(res.text,'html.parser')
        # recuperation de tous les containers
        containers=soup.find_all('div',class_='listing-card__content p-2')
        data=[]
        for container in containers:
            try:
    
                # scrappons la marque, modele, annee
                gen_inf=container.find ('h2',class_='listing-card__header__title mb-md-2 mb-0').text.strip().split()
    
                # marque
                marque=gen_inf[0]
                # modele
                modele=' '.join(gen_inf[1:-1])
                # annee
                annee=gen_inf[-1]
    
                # Scrappons prix, adresse, kilometrage=
                # prix
                prix=container.find('h3',class_='listing-card__header__price font-weight-bold text-uppercase mb-0').text.strip().replace("\u202f", "").replace(" F CFA", "")
                # adresse
                adresse=container.find('div',class_='col-12 entry-zone-address').text.strip().replace("\n", "")
                # kilometrage
                kilometrage=gen_inf2[1].text.strip().replace(" km", "")
                gen_inf2=container.find_all('li', class_='listing-card__attribute list-inline-item')
                
                dic={'marque': marque,
                      'modele':modele,
                      'annee':annee,
                      'prix':prix,
                      'adresse':adresse,
                      'kilometrage':kilometrage}
    
                data.append(dic)
            except:
                pass
        DF=pd.DataFrame(data)
        df=pd.concat([df,DF], axis=0 ).reset_index(drop=True)

    return df   


st.sidebar.header('**Menu de lapplication**')

Pages = st.sidebar.selectbox('**Index des pages**', list([int(p) for p in np.arange(2, 600)]))
Choix = st.sidebar.selectbox('**Menu**', ['Scrape des données via beautifulSoup', 'Télécharger Données scrapées', 'Tableau de bord Data', 'Evaluation Application'])



add_bg_from_local('img_background.jpg') 


if Choix=='Scrape des données via beautifulSoup':

    Voiture_data_gl = load_voiture_data(Pages)
    Scooter_data_gl = load_scooter_data(Pages)
    
    load(Voiture_data_gl, 'Données sur Voitures', '1', '101')
    load(Scooter_data_gl, 'Données sur Scooter', '2', '102')

elif Choix == 'Télécharger Données scrapées': 
    Voiture = pd.read_csv('data/data1_voiture.csv')
    Scooter = pd.read_csv('data/data2_scooter.csv') 
    Location = pd.read_csv('data/data3_location.csv') 

    load(Voiture, 'Voiture', '1', '101')
    load(Scooter, 'Scooter', '2', '102')
    load(Location, 'Location', '3', '103')

elif  Choix == 'Tableau de bord Data': 
    df1 = pd.read_csv('data/data1_voiture.csv')
    df2 = pd.read_csv('data/data2_scooter.csv')
    df3 = pd.read_csv('data/data3_location.csv')

    col1, col2= st.columns(2)

    with col1:
        plot1= plt.figure(figsize=(20,10))
        color = (0.2, 
                 0.4, 
                 0.2, 
                 0.6 
                 )
        plt.bar(df1.marque.value_counts()[:5].index, df1.marque.value_counts()[:5].values, color = color)
        plt.title('**Top 05 des voitures plus vendus**')
        plt.xlabel('marque')
        st.pyplot(plot1)

    with col2:
        plot2 = plt.figure(figsize=(20,10))
        color = (0.5, # redness
         0.7, 
         0.9, 
         0.6 
         )
        plt.bar(df2.marque.value_counts()[:5].index, df2.marque.value_counts()[:5].values, color = color)
        plt.title('**Top 05 les motos les plus vendus**')
        plt.xlabel('marque')
        st.pyplot(plot2)
    

else :

    st.markdown("<h3 style='text-align: center;'>Donnez votre Feedback pour appreciation</h3>", unsafe_allow_html=True)

    # centrer les deux boutons
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Evaluation kobotoolbox"):
            st.markdown(
                '<meta http-equiv="refresh" content="0; url=https://ee.kobotoolbox.org/x/NUzlqKUi">',
                unsafe_allow_html=True
            )

    with col2:
        if st.button("Evaluation Google Forms"):
            st.markdown(
                '<meta http-equiv="refresh" content="0; url=https://forms.gle/p624DYp8Xw8PBux18">',
                unsafe_allow_html=True
            )


#Pieds de page de notre application
footer_style = """
<style>
.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: white; 
    color: black;
    text-align: center;
    padding: 10px; 
    border-top: 1px solid #e1e1e1; 
</style>
<div class="footer">
    <p>Developed with Streamlit.io ❤️ by <b>DOGO AMINE ABAKOURA</b></p>
</div>
"""

st.markdown(footer_style, unsafe_allow_html=True)



 











