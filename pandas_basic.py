import pandas as pd
data= {
    "Category" :["Food","Travel","Food","Shopping"],
    "Amount": [150,200,300,430],
    "Date":["2025-01-01","2025-01-04","2025-02-08","2025-02-20"]
}
df=pd.DataFrame(data)
category_total= df.groupby("Category")["Amount"].sum()
category_total.plot(kind ="bar",title="Expense using category")
import matplotlib.pyplot as plt
plt.show()
