# run cloud tasks
[group('cloud')]
cloud: cloud-auth cloud-settings

# authenticate to cloud
[group('cloud')]
cloud-auth:
    gcloud auth login --update-adc

# configure cloud settings
[group('cloud')]
cloud-settings:
    gcloud config set core/project $GOOGLE_CLOUD_PROJECT
    gcloud config list
