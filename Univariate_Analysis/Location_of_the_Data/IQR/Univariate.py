import pandas as pd
import numpy as np
class Univariate():
    def iqr(dataset):
        quans=[]
        descriptive=pd.DataFrame(index=['Mean','Median','Mode','Q1:25%','Q2:50%','Q3:75%','99%','Q4:100%','IQR','1.5rate','Lesser','Greater','Min','Max'],columns=quans)
        for columnName in dataset.columns:
            if dataset[columnName].dtype == 'str':
                pass
            else:
                quans.append(columnName)
                descriptive.loc['Mean',columnName]=dataset[columnName].mean()
                descriptive.loc['Median',columnName]=dataset[columnName].median()
                descriptive.loc['Mode',columnName]=dataset[columnName].mode()[0]
                descriptive.loc['Q1:25%',columnName]=dataset.describe()[columnName]['25%']
                descriptive.loc['Q2:50%',columnName]=dataset.describe()[columnName]['50%']
                descriptive.loc['Q3:75%',columnName]=dataset.describe()[columnName]['75%']
                descriptive.loc['99%',columnName]=np.percentile(dataset[columnName],99)
                descriptive.loc['Q4:100%',columnName]=dataset.describe()[columnName]['max']
                descriptive.loc['IQR',columnName]=descriptive.loc['Q3:75%',columnName]-descriptive.loc['Q1:25%',columnName]
                descriptive.loc['1.5rate',columnName]=1.5*descriptive.loc['IQR',columnName]
                descriptive.loc['Lesser',columnName]=descriptive.loc['Q1:25%',columnName]-descriptive.loc['1.5rate',columnName]
                descriptive.loc['Greater',columnName]=descriptive.loc['Q3:75%',columnName]+descriptive.loc['1.5rate',columnName]
                descriptive.loc['Min',columnName]=dataset[columnName].min()
                descriptive.loc['Max',columnName]=dataset[columnName].max()
        return descriptive

    def findOutlier(dataset):
        quans=[]
        lesser=[]
        greater=[]
        descriptive=pd.DataFrame(index=['Mean','Median','Mode','Q1:25%','Q2:50%','Q3:75%','99%','Q4:100%','IQR','1.5rate','Lesser','Greater','Min','Max'],columns=quans)
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'str':
                pass
            else:
                quans.append(columnName)
                descriptive.loc["Q1:25%",columnName]=dataset.describe()[columnName]['25%']
                descriptive.loc["Q2:50%",columnName]=dataset.describe()[columnName]['50%']
                descriptive.loc["Q3:75%",columnName]=dataset.describe()[columnName]['75%']
                descriptive.loc["99%",columnName]=np.percentile(dataset[columnName],99)
                descriptive.loc["Q4:100%",columnName]=dataset.describe()[columnName]['max']
                descriptive.loc['IQR',columnName]=descriptive.loc["Q3:75%",columnName]-descriptive.loc["Q1:25%",columnName]
                descriptive.loc['1.5rate',columnName]=1.5*descriptive.loc['IQR',columnName]
                descriptive.loc['Lesser',columnName]=descriptive.loc["Q1:25%",columnName]-descriptive.loc['1.5rate',columnName]
                descriptive.loc['Greater',columnName]=descriptive.loc['Q3:75%',columnName]+descriptive.loc['1.5rate',columnName]
                descriptive.loc['Min',columnName]=dataset[columnName].min()
                descriptive.loc['Max',columnName]=dataset[columnName].max()
                if descriptive.loc['Min',columnName] < descriptive.loc['Lesser',columnName]:
                    lesser.append(columnName)
                if descriptive.loc['Max',columnName] > descriptive.loc['Greater',columnName]:
                    greater.append(columnName)
        return lesser,greater