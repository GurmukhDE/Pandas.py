#!/usr/bin/env python
# coding: utf-8

# In[ ]:


for i in range(5):
    print(i, end = '')


# In[ ]:


h= 10
while h>5:
    print(h)
    h = 1


# In[ ]:


n =  int(input())
for i in range(1, n, 1): # here start=1, stop=n (it doesn't include n), 
                       # stride=1
    print(i)


# In[1]:


n = int(input())
for i in range(1, n, 1):
    print(i)


# In[2]:


n = int(input())
for i in range (n): # here start=0, stop=n (it doesn't include n), 
                       # stride=1
    print(i)


# In[3]:


n - int(input())
for i in range(1,n):
    print(i)


# In[6]:


n = 3
for i in range(1,4,1):
    print(i)


# In[12]:


#change in print fuction
for i in range(4):
    print(1,end=' * * * ')


# In[17]:


for i in range(1,n,1): # start  = 1, Stop = n(it does not include n), Step size = 1
    print(i)


# In[18]:


for i in range(1,n,1):
    print(i)


# # Code Optimization(Fucntions!)

# ### Factorial!
# 

# In[36]:



multiply = 1
for i in range(1,6):
    multiply = multiply*i
multiply


# In[35]:


f=1
for i in range(1,6):
    f=f*i
f    
    


# ## def function

# In[47]:


def fac(n):
    n_fact=1
    for i in range(1,n+1):
        n_fact = n_fact*i
    return (n_fact)


# In[56]:


fac(8)


# In[59]:


t=5
r=4
fac(t)/(fac(r)*fac(t-r))


# In[60]:


import numpy as np


# ## arange = a - range

# In[62]:


np.arange(0,10)#Arange function


# In[64]:


np.arange(0,11,2)


# ## linspace = Linear space

# In[65]:


np.linspace(0,10,3)


# In[66]:


np.linspace(0,10)


# In[67]:


np.linspace(10,50,5)


# In[70]:


np.linspace(0,50)


# In[1]:


import numpy as np
import pandas as pd


# In[2]:


labels = ['a','b','c']
my_list = [10,20,30]
arr = np.array([10,20,30])
arr


# In[3]:


pd.Series(data = my_list)


# In[4]:


pd.Series(data = my_list, index = labels)


# In[5]:


pd.Series(my_list, labels)


# ### how to use the Indexing in Pandas

# In[95]:


#Lets create two series and understand the funda


# In[5]:


import pandas as pd


# In[7]:


ser1 = pd.Series([1,2,3,4], index = ['USA','Germany','USSR','Japan'])
ser1


# In[8]:


ser2 = pd.Series([1,2,5,4], index = ['USA','Germany', 'Italy','Japan'])
ser2


# In[9]:


ser1+ser2


# ## loc and iloc

# In[ ]:


#loc = means to locking the location with names
#iloc = means to locking the index. =[here i means index] 


# In[8]:


data= pd.read_csv('https://raw.githubusercontent.com/uiuc-cse/data-fa14/gh-pages/data/iris.csv')
data.head()


# In[9]:


df= pd.DataFrame(data)
df


# In[10]:


#now let's change the column header of the files as it currently showing as 	sepal_length	sepal_width	petal_length	petal_width
#how we wil change it?. lets scrap it.

df.columns


# In[11]:


df.columns = ['sl','sw','pl','pw', 'flower_type']
df


# In[12]:


df.loc[[1,2,3],['pl','sw']]


# In[13]:


df.loc[[5,2,3],['pl','sw']]


# In[14]:


df.iloc[[1,3,7],[0]]


# In[15]:


data.head(n=30)


# In[16]:


#we can also enquire the the colomn as well.

df.columns


# In[17]:


data.head(5)


# In[18]:


df.shape


# In[19]:


df.dtypes


# In[20]:


df.columns = ['sl','sw','pl','pw', 'flower_type']
df


# In[21]:


df.describe()


# In[22]:


df.describe(include='all')# it will give us the entire data description


# In[23]:


df['sl']


# In[22]:


df.isnull().sum()


# In[24]:


df.isnull()


# In[25]:


#if i want to count the null values in a perticular column.
df[['sl', 'sw']].isnull().sum()


# In[26]:


df[['sl', 'sw']]


# In[27]:


#for unique value 
df['sl'].unique()


# In[28]:


for i in range(3): #For loops for patterns
    print('* '*3)


# In[282]:


for i in range(3):
    for i in range(3):
        print("*", end="    " )


# In[30]:


import numpy as np
import pandas as pd


# In[ ]:





# In[31]:


df = pd.DataFrame({'A':[1,2,3,np.nan],
                   'B':[5,7,np.nan,np.nan],
                     'C':[1,2,3,5]})
df


# In[32]:


df.dropna(axis=0,thresh=2)


# In[33]:


df['B'].fillna(value=3, inplace = True)


# In[31]:


df.info()


# In[34]:


import pandas as pd


# In[35]:


df = pd.DataFrame({'Col1':[1,2,3,4],'col2':[222,333,444,555],'col3':['abc','def','ghi','xyz']})
df.head()


# In[36]:


df['Col1']>2


# In[37]:


df[df['Col1']>2]


# In[72]:


df['Col1']>2


# In[66]:


df['Col1'].fillna(value=9, inplace=True)


# In[83]:


df.iloc[1,1]=7


# In[82]:


df['Col1'].fillna(df['Col1'].mean())


# In[81]:


df[(df['Col1']>2) | (df['col2']==444)]


# In[93]:


for i in df.columns:
    df[i].fillna(value = df[i].mean(), inplace = True)


# In[112]:


df = pd.DataFrame({'A':[1,2,3,np.nan],
                   'B':[5,7,np.nan,np.nan],
                     'C':[1,2,3,5]})
df


# In[113]:


df['gender'] = 'Female'
df


# In[115]:


df.iloc[0:2,3]='male'
df


# In[117]:


df.loc[0:2,3]='male'


# In[118]:


type(df)


# In[121]:


df.iloc[0:2,3]='male'


# In[137]:


def f(s):
    if s=='male':
        return 0
    else:
        return 1


# In[138]:


f('male')


# In[139]:


f('female')


# In[140]:


f('female')
df.gender


# In[153]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




