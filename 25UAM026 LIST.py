#!/usr/bin/env python
# coding: utf-8

# LIST
# 

# In[2]:


fruits=['apple','mango','banana']
print(fruits)


# In[3]:


print(fruits[1])


# In[4]:


print(fruits[1:3])


# In[5]:


print(len(fruits))


# In[6]:


fruits[1]="orange"
print(fruits)


# In[7]:


fruits=["apple","mango","banana"]
fruits.append("papaya")
print(fruits)


# In[10]:


fruits=["apple","mango","banana"]
fruits.remove("mango")
print(fruits)


# In[11]:


fruits=["apple","mango","banana"]
fruits.sort()
print(fruits)


# In[13]:


fruits=["apple","mango","banana"]
fruits.sort(reverse = True)
print(fruits)


# In[15]:


fruits=["apple","mango","banana"]
fruits.extend(["cherry","orange"])
print(fruits)


# In[18]:


fruits=["apple","mango","banana"]
fruits.insert(1,"cherry")
print(fruits)


# In[ ]:




