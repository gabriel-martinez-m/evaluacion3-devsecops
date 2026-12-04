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
                docker rm -f zap-scanner || true
                docker run --name zap-scanner --network devsecops-net \
                  ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
                  -t "http://$APP_CONTAINER:5000/?input=test" \
                  -r zap_report.html || true
                mkdir -p zap-report
                docker cp zap-scanner:/zap/wrk/zap_report.html ./zap-report/zap_report.html || true
                docker rm -f zap-scanner || true
                '''
            }
        }
    }
}
