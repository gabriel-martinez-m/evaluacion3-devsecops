pipeline {
    agent any
    environment {
        APP_IMAGE = "app-eval3"
        APP_CONTAINER = "app-eval3"
    }
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t $APP_IMAGE .'
            }
        }
        stage('Test') {
            steps {
                sh 'docker run --rm $APP_IMAGE pytest'
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                docker rm -f $APP_CONTAINER || true
                docker run -d --name $APP_CONTAINER --network devsecops-net -p 5000:5000 $APP_IMAGE
                sleep 4
                '''
            }
        }
        stage('Security Test (OWASP ZAP)') {
            steps {
                sh '''
                docker run --rm --network devsecops-net \
                  -v /home/kali/zap-report:/zap/wrk/:rw \
                  ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
                  -t "http://$APP_CONTAINER:5000/?input=test" \
                  -r zap_report_mitigado.html || true
                '''
            }
        }
    }
}
