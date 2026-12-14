pipeline {

    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
    }

    parameters {
        string(
            name: 'PYTHON_EXE',
            defaultValue: 'python',
            description: 'Ruta del ejecutable Python'
        )
    }

    environment {
        PYTHONUTF8 = '1'
        MPLBACKEND = 'Agg'
    }

    stages {

        stage('1. Descargar repositorio') {
            steps {
                checkout scm
                echo 'Repositorio descargado correctamente'
            }
        }

        stage('2. Configurar entorno Python') {
            steps {
                bat '''
                    "%PYTHON_EXE%" --version
                    if errorlevel 1 exit /b 1

                    "%PYTHON_EXE%" -m venv .venv-ci
                    if errorlevel 1 exit /b 1

                    .venv-ci\\Scripts\\python.exe -m pip install --upgrade pip
                    if errorlevel 1 exit /b 1

                    .venv-ci\\Scripts\\python.exe -m pip install -r requirements.txt
                    if errorlevel 1 exit /b 1

                    .venv-ci\\Scripts\\python.exe -m ipykernel install --sys-prefix --name python3
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('3. Verificar MongoDB') {
            steps {
                bat '''
                    .venv-ci\\Scripts\\python.exe -c "from pymongo import MongoClient; c=MongoClient('mongodb://localhost:27017',serverSelectionTimeoutMS=5000); print(c.admin.command('ping')); c.close()"
                '''
            }
        }

        stage('4. Ejecutar flujo Big Data') {
            steps {
                bat '''
                    .venv-ci\\Scripts\\python.exe -u main.py
                '''
            }
        }

        stage('5. Validar resultados') {
            steps {
                bat '''
                    .venv-ci\\Scripts\\python.exe -c "import pandas as pd; from pathlib import Path; a=pd.read_csv('data/pacientes.csv'); b=pd.read_csv('database/pacientes_clean.csv'); assert len(a)==100000; assert not b.empty; assert b.isna().sum().sum()==0; assert b.duplicated().sum()==0; assert len(list(Path('reports').glob('*.png')))==4; print('VALIDACION EXITOSA'); print('Registros originales:',len(a)); print('Registros limpios:',len(b))"
                '''
            }
        }

        stage('6. Almacenar artefactos') {
            steps {
                archiveArtifacts artifacts: 'reports/*.png,database/*.csv,executed/*.ipynb',
                                 fingerprint: true

                echo 'Artefactos almacenados correctamente'
            }
        }

    }

    post {

        success {
            echo 'SALUDDIGITAL_2026 - BUILD SUCCESS'
        }

        failure {
            echo 'ERROR: Revisar Console Output'
        }

        always {
            echo 'Proceso de integracion continua finalizado'
        }

    }

}