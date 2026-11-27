 <div align="center">

# 🚀 HADOOP MAPREDUCE PROJECT

### Analyse des ventes par ville – Big Data

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=23&duration=2500&pause=800&color=00B4D8&center=true&vCenter=true&width=650&lines=Welcome+to+Hadoop+MapReduce;Processing+4%2C138%2C476+Records;Distributed+Computing+with+Python;Analyzing+103+Cities!" />

![Hadoop](https://img.shields.io/badge/Hadoop-2.7.2-FFCC00?style=for-the-badge&logo=apachehadoop&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.5.2-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![MapReduce](https://img.shields.io/badge/Big_Data-MapReduce-00B4D8?style=for-the-badge)

</div>

---

## 🌍 1. Présentation du projet

Ce projet consiste à utiliser **Apache Hadoop et Python** pour effectuer un traitement distribué de données volumineuses à l'aide du modèle MapReduce.

L'objectif principal est de calculer le montant total des achats pour chaque ville à partir d'un dataset contenant plus de **4 millions d'enregistrements**.

Le traitement est réalisé à l'aide de Hadoop Streaming dans un environnement Docker.

## 🎯 2. Objectifs

- Comprendre le fonctionnement d'Apache Hadoop.
- Découvrir le système de fichiers distribué HDFS.
- Utiliser Docker pour gérer les conteneurs Hadoop.
- Développer un programme Mapper avec Python.
- Développer un programme Reducer avec Python.
- Exécuter un traitement distribué avec Hadoop Streaming.
- Analyser les résultats obtenus pour chaque ville.

## 🛠️ 3. Technologies utilisées

| Technologie | Version / Utilisation |
|---|---|
| Apache Hadoop | 2.7.2 |
| Python | 3.5.2 |
| Docker | Conteneurisation |
| Hadoop Streaming | Traitement MapReduce |
| HDFS | Stockage distribué |
| Visual Studio Code | Développement |

## 📁 4. Structure du projet

```text
projet_Hadoop/
│
├── captures/
│   ├── 01_docker_containers.png
│   ├── 02_hadoop_master_services.png
│   ├── 03_hadoop_slave1_services.png
│   ├── 04_hadoop_slave2_services.png
│   ├── 05_01_namenode_web_interface.png
│   ├── 05_02_namenode_web_interface.png
│   ├── 06_yarn_resource_manager.png
│   ├── 07_mapper_code.png
│   ├── 08_reducer_code.png
│   ├── 09_mapreduce_results.png
│   ├── 10_number_of_cities.png
│   └── 11_hdfs_input_file.png
│
├── data/
│
├── mapper/
│   └── mapper.py
│
├── output/
│
├── reducer/
│   └── reducer.py
│
├── README.md
├── resultats.txt
└── RAPPORT DE PROJET.pptx
```

## ⚙️ 5. Fonctionnement du projet

Le projet est réalisé en plusieurs étapes :

**Étape 1 – Configuration de l'environnement**

- Création et démarrage des conteneurs Docker.
- Configuration du cluster Hadoop.
- Vérification des services Master et Slaves.

**Étape 2 – Préparation des données**

- Chargement du dataset.
- Importation du fichier d'entrée dans HDFS.
- Vérification de la présence du fichier dans HDFS.

**Étape 3 – Développement du Mapper**

Le Mapper extrait les informations nécessaires à partir des enregistrements :

- Ville.
- Montant de l'achat.

**Étape 4 – Shuffle and Sort**

Hadoop regroupe automatiquement les données selon la ville.

**Étape 5 – Développement du Reducer**

Le Reducer calcule le montant total des achats pour chaque ville.

**Étape 6 – Exécution MapReduce**

Hadoop Streaming exécute les scripts Python dans l'environnement Hadoop.

**Étape 7 – Récupération des résultats**

Les résultats sont récupérés et enregistrés dans `resultats.txt`.

## 🔄 6. Architecture MapReduce

```text
          DATASET
      4,138,476 records
              |
              ▼
        DOCKER CLUSTER
         HADOOP + HDFS
              |
              ▼
           MAPPER
       Extraction des villes
        et des montants
              |
              ▼
       SHUFFLE & SORT
       Groupement par ville
              |
              ▼
           REDUCER
       Calcul des montants
           totaux
              |
              ▼
        RESULTATS FINAUX
           103 villes
```

## 📸 7. Captures d'écran du projet

### 🐳 Environnement Docker et Hadoop

<div align="center">

**01 – Conteneurs Docker**

<img src="captures/01_docker_containers.png" width="90%"/>

**02 – Services Hadoop Master**

<img src="captures/02_hadoop_master_services.png" width="90%"/>

**03 – Services Hadoop Slave 1**

<img src="captures/03_hadoop_slave1_services.png" width="90%"/>

**04 – Services Hadoop Slave 2**

<img src="captures/04_hadoop_slave2_services.png" width="90%"/>

</div>

### 🌐 Interfaces Web Hadoop

<div align="center">

**05.1 – NameNode Web Interface**

<img src="captures/05_01_namenode_web_interface.png" width="90%"/>

**05.2 – NameNode Web Interface**

<img src="captures/05_02_namenode_web_interface.png" width="90%"/>

**06 – YARN Resource Manager**

<img src="captures/06_yarn_resource_manager.png" width="90%"/>

</div>

### 💻 Développement Python

<div align="center">

**07 – Mapper Python**

<img src="captures/07_mapper_code.png" width="90%"/>

**08 – Reducer Python**

<img src="captures/08_reducer_code.png" width="90%"/>

</div>

### 📊 Exécution et résultats

<div align="center">

**09 – Résultats MapReduce**

<img src="captures/09_mapreduce_results.png" width="90%"/>

**10 – Nombre de villes obtenues**

<img src="captures/10_number_of_cities.png" width="90%"/>

**11 – Fichier d'entrée dans HDFS**

<img src="captures/11_hdfs_input_file.png" width="90%"/>

</div>

## 📈 8. Résultats obtenus

<details>
<summary>📊 Consulter les résultats du traitement</summary>

| Indicateur | Résultat |
|---|---:|
| Nombre d'enregistrements traités | 4 138 476 |
| Nombre de villes analysées | 103 |
| État de l'exécution | SUCCESS |
| Fichier des résultats | resultats.txt |

Le traitement MapReduce a été exécuté avec succès et a permis de produire les totaux des achats pour les différentes villes.

</details>

<div align="center">

![Records](https://img.shields.io/badge/Records-4%2C138%2C476-0077B6?style=for-the-badge)
![Cities](https://img.shields.io/badge/Cities-103-00B4D8?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-SUCCESS-2ECC71?style=for-the-badge)

</div>

## 📑 9. Rapport du projet

Le rapport complet est disponible dans le fichier :

**`RAPPORT DE PROJET.pptx`**

Il présente les différentes étapes de réalisation du projet ainsi que les résultats obtenus.

## 👩‍💻 10. Conclusion

Ce projet nous a permis de mettre en pratique les concepts fondamentaux du Big Data à travers Apache Hadoop et le modèle MapReduce.

Grâce à Docker, HDFS, Hadoop Streaming et Python, nous avons pu traiter plus de 4 millions d'enregistrements et obtenir une analyse des ventes répartie sur 103 villes.

<div align="center">

### ⭐ THANK YOU FOR VISITING THIS PROJECT!

**APACHE HADOOP • PYTHON • DOCKER • BIG DATA**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0077B6,50:00B4D8,100:48CAE4&height=110&section=footer" width="100%"/>

</div>