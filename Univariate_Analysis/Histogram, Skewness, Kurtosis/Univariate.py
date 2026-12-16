import pandas as pd
import numpy as np
class Univariate():
    def skewKurtosis(dataset):
        quans=[]
        dataTable=pd.DataFrame(index=['Mean','Median','Mode','Q1:25%','Q2:50%','Q3:75%','99%','Q4:100%','IQR','1.5rate','Lesser','Greater','Min','Max','Skewness','Kurtosis'],columns=quans)
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'str':
                pass
            else:
                quans.append(columnName)
                dataTable.loc["Mean",columnName]=dataset[columnName].mean()
                dataTable.loc["Median",columnName]=dataset[columnName].median()
                dataTable.loc["Mode",columnName]=dataset[columnName].mode()[0]
                dataTable.loc["Q1:25%",columnName]=dataset.describe()[columnName]['25%']
                dataTable.loc["Q2:50%",columnName]=dataset.describe()[columnName]['50%']
                dataTable.loc["Q3:75%",columnName]=dataset.describe()[columnName]['75%']
                dataTable.loc["99%",columnName]=np.percentile(dataset[columnName],99)
                dataTable.loc["Q4:100%",columnName]=dataset.describe()[columnName]['max']
                dataTable.loc['IQR',columnName]=dataTable.loc["Q3:75%",columnName]-dataTable.loc["Q1:25%",columnName]
                dataTable.loc['1.5rate',columnName]=1.5*dataTable.loc['IQR',columnName]
                dataTable.loc['Lesser',columnName]=dataTable.loc["Q1:25%",columnName]-dataTable.loc['1.5rate',columnName]
                dataTable.loc['Greater',columnName]=dataTable.loc['Q3:75%',columnName]+dataTable.loc['1.5rate',columnName]
                dataTable.loc['Min',columnName]=dataset[columnName].min()
                dataTable.loc['Max',columnName]=dataset[columnName].max()
                dataTable.loc['Skewness',columnName]=dataset[columnName].skew()
                dataTable.loc['Kurtosis',columnName]=dataset[columnName].kurtosis()
        return dataTable