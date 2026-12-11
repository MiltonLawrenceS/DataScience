import pandas as pd
class Univariate():
    def freqTable(columnName,dataset):
        freqTable=pd.DataFrame(columns=["Unique_values","Frequency","Relative_frequency","Cumsum"])
        freqTable["Unique_values"]=dataset[columnName].value_counts().index
        freqTable["Frequency"]=dataset[columnName].value_counts().values
        freqTable["Relative_frequency"]=freqTable["Frequency"]/len(freqTable["Unique_values"])
        freqTable["Cumsum"]=freqTable["Relative_frequency"].cumsum()
        return freqTable