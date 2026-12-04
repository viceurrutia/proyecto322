pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'ETAPA 1: BUILD - Compilando codigo fuente'
                sh 'python3 -m py_compile app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'ETAPA 2: TEST - Ejecutando pruebas unitarias'
                sh 'python3 -m unittest discover -v'
            }
        }

        stage('Analyze') {
            steps {
                echo 'ETAPA 3: ANALYZE - Analisis estatico con SonarQube'
                script {
                    def scannerHome = tool 'SonarScanner'
                    withSonarQubeEnv('SonarQube') {
                        sh "${scannerHome}/bin/sonar-scanner -Dsonar.projectKey=proyecto-322 -Dsonar.sources=."
                    }
                }
            }
        }

        stage('Security Test') {
            steps {
                echo 'ETAPA 4: SECURITY TEST - OWASP Dependency-Check y OWASP ZAP'
                catchError(buildResult: 'SUCCESS', stageResult: 'UNSTABLE') {
                    dependencyCheck additionalArguments: '--scan ./ --enableExperimental --nvdApiKey B219965C-1BF0-F111-837A-0EBF96DE670D --format HTML --format XML', odcInstallation: 'DP-Check'
                }
                sh '''
                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://host.docker.internal:8090/JSON/spider/action/scan/?url=http://host.docker.internal:5000/hello?name=TEST').read().decode())"
                    sleep 10
                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://host.docker.internal:8090/JSON/ascan/action/scan/?url=http://host.docker.internal:5000/hello?name=TEST').read().decode())"
                    sleep 15
                    python3 -c "import urllib.request; open('zap_report.html','wb').write(urllib.request.urlopen('http://host.docker.internal:8090/OTHER/core/other/htmlreport/').read())"
                    echo 'Reporte OWASP ZAP generado correctamente'
                '''
            }
        }

        stage('Deploy') {
            steps {
                echo 'ETAPA 5: DEPLOY - Verificando aplicacion en entorno de prueba'
                sh '''
                    mkdir -p despliegue
                    cp app.py requirements.txt despliegue/
                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://host.docker.internal:5000/hello?name=TEST').read().decode())"
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'zap_report.html, dependency-check-report.*', allowEmptyArchive: true
        }
        success {
            echo 'PIPELINE DEVSECOPS COMPLETADO CORRECTAMENTE'
        }
    }
}