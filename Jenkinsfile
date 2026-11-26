
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {

        // ETAPA 1: Clonación del repositorio
        stage('1. Clonar repositorio') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/MrBlair30/proyecto-pipeline.git'
            }
        }

        // ETAPA 2: Instalación de dependencias
        stage('2. Instalar dependencias') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        // ETAPA 3: Ejecución de pruebas
        stage('3. Ejecutar pruebas') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v
                '''
            }
        }

        // ETAPA 4: Construcción del proyecto
        stage('4. Construir proyecto') {
            steps {
                sh '''
                    .venv/bin/python build.py
                    echo "Verificando archivos construidos..."
                    ls -la dist
                    test -f dist/app.py
                    test -f dist/README.md
                '''
            }
        }

        // ETAPA 5: Simulación de despliegue
        stage('5. Simular despliegue') {
            steps {
                echo 'Despliegue realizado correctamente en ambiente de pruebas'
            }
        }
    }

    post {
        success {
            echo 'PIPELINE COMPLETADO CORRECTAMENTE'
        }

        failure {
            echo 'EL PIPELINE PRESENTÓ UN ERROR'
        }
    }
}
