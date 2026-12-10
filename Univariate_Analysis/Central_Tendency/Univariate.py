import pandas as pd
class Univariate():
    def central(dataset):
        quans=[]
        descriptive=pd.DataFrame(index=['Mean','Median','Mode'],columns=quans)
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'str':
                pass
            else:
                quans.append(columnName)
                descriptive.loc["Mean",columnName]=dataset[columnName].mean()
                descriptive.loc["Median",columnName]=dataset[columnName].median()
                descriptive.loc["Mode",columnName]=dataset[columnName].mode()[0]
        return descriptive