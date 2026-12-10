import pandas as pd
import numpy as np
class Univariate():
    def percentile(dataset):
        quans=[]
        descriptive=pd.DataFrame(index=['Mean','Median','Mode','Q1:25%','Q2:50%','Q3:75%','99%','Q4:100%'],columns=quans)
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'str':
                pass
            else:
                quans.append(columnName)
                descriptive.loc["Mean",columnName]=dataset[columnName].mean()
                descriptive.loc["Median",columnName]=dataset[columnName].median()
                descriptive.loc["Mode",columnName]=dataset[columnName].mode()[0]
                descriptive.loc["Q1:25%",columnName]=dataset.describe()[columnName]['25%']
                descriptive.loc["Q2:50%",columnName]=dataset.describe()[columnName]['50%']
                descriptive.loc["Q3:75%",columnName]=dataset.describe()[columnName]['75%']
                descriptive.loc["99%",columnName]=np.percentile(dataset[columnName],99)
                descriptive.loc["Q4:100%",columnName]=dataset.describe()[columnName]['max']
        return descriptive