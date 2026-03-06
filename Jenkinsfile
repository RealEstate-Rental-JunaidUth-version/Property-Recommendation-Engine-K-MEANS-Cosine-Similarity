@Library('my-shared-library') _

pythonPipeline(
    dockerUser: 'junaiduthman',
    appName: 'property-recommendation-engine',
    hfRepo: 'JunaidUTH/property-recommendation-engine',
    modelFiles: [
        [name: 'k_means_model.pkl', targetDir: 'model/models'],
        [name: 'preprocessor.pkl', targetDir: 'model/models'],
        [name: 'property_feature_matrix.npy', targetDir: 'model/data']
    ]
)
