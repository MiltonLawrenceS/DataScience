class Univariate():
    def quanQual(dataset):
        quan=[]
        qual=[]
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'str':
                qual.append(columnName)
            else:
                quan.append(columnName)
        return quan,qual