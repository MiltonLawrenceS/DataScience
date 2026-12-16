import pandas as pd
class Univariate():
    def varianceStd(dataset):
        quans=[]
        dataTable=pd.DataFrame(index=['Variance','STD'],columns=quans)
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'str':
                pass
            else:
                quans.append(columnName)
                dataTable.loc['Variance',columnName]=dataset[columnName].var()
                dataTable.loc['STD',columnName]=dataset[columnName].std()
        return dataTable