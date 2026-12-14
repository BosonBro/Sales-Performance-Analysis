#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# In[2]:


'''Load Excel file into data frame and remove Team Average Row'''
file = '/home/9305ec59-5b1c-43a9-af36-3ed182cbf122/anaconda_projects/e2925ba6-86ca-4b5d-81de-803c0c7f2ec4/Altamonte_8UKNJ_Certified_Expert_Performance.xlsx'
df = pd.read_excel(file,sheet_name='Performance Data',header=[3])
df = df[0:7]
df


# In[3]:


'''Convert all rep names except mine to initials to protect privacy'''
df['Rep'] = ['AB','EG','Andre Greaves','TI','ML','YR','ZR']
df['Rep']


# In[4]:


'''Simplify column titles to make them easier to understand for non-telecom audiences'''
df.columns = ['Rep','3 Month Average Internet Sales','June Overall Sales','June Phone Sales','June Internet Sales','July Overall Sales','July Phone Sales','July Internet Sales','August Overall Sales','August Phone Sales','August Internet Sales']
df.columns


# In[5]:


'''Convert floats into percentage points'''
df[['3 Month Average Internet Sales','June Overall Sales','June Phone Sales','June Internet Sales','July Overall Sales','July Phone Sales','July Internet Sales','August Overall Sales','August Phone Sales','August Internet Sales']] = df[['3 Month Average Internet Sales','June Overall Sales','June Phone Sales','June Internet Sales','July Overall Sales','July Phone Sales','July Internet Sales','August Overall Sales','August Phone Sales','August Internet Sales']] * 100
df


# In[6]:


'''Create a column for the 3 month average phone sales of the team'''
df['3 Month Average Phone Sales'] = df[['June Phone Sales','July Phone Sales','August Phone Sales']].mean(axis=1)
df['3 Month Average Phone Sales'] = df['3 Month Average Phone Sales'].round(1)
df['3 Month Average Phone Sales']


# In[7]:


'''Change the location of 3 Month Average Internet Sales column to the end of the data frame'''
col = df.pop('3 Month Average Internet Sales')
df.insert(11,'3 Month Average Internet Sales',col)
df


# In[8]:


'''Create a column for 3 month average overall sales'''
df['3 Month Average Overall Sales'] = df[['June Overall Sales','July Overall Sales','August Overall Sales']].mean(axis=1)
df['3 Month Average Overall Sales'] = df['3 Month Average Overall Sales'].round(1)
df['3 Month Average Overall Sales']


# In[9]:


'''Wrangled data frame'''
df.to_excel('Performance_Data_ATT_Jun-Aug_Wrangled.xlsx',index=False)
df


# In[10]:


'''Bar graph of average sales'''
avg_sales_bar = df.plot(kind='bar',
                        x='Rep',
                        y=['3 Month Average Phone Sales','3 Month Average Internet Sales','3 Month Average Overall Sales'],
                        xlabel='Sales Consultants',
                        ylabel='Percent to Goal',
                        rot=360,
                        figsize=(12,6),
                        title='Average Percent to Goal for AT&T Sales Consultants - June 2025 to August 2025'
                       )
plt.savefig('Average Percent to Goal_June-Aug.png', dpi=300, bbox_inches='tight')
plt.show()


'''Create a function to process analysis without words being cutoff before the next line.'''
import textwrap

def word_processor(textblock):
    block = textblock
    cleaned = textwrap.dedent(block).strip()
    wrapped = textwrap.fill(cleaned, width=140, break_long_words=False)
    print(wrapped)
    
    
analysis_1 = '''Before diving into this analysis, it is important to note that overall sales is not limited to the two key metrics displayed.
It includes data gross adds such as tablets and watches, protection, other add-ons, etc.
Looking at this chart, the first thing that stands out is that only 2 reps, myself and YR, averaged over 100% in overall sales for the time period.
That is essentially a 28.5% success rate for the team.
While YR led the store with an outstanding run in phone sales, his internet sales were not desirable.
I was the only rep who averaged over 100% overall and in both key metrics.
Another thing to note is that AB and EG were at the bottom of the rankings. They were both new so that context offers immediate implications.
The smart move from leadership would be to prioritize upskilling in the key metrics while emphasizing internet sales which has the most room for improvement.'''

word_processor(analysis_1)
      


# In[11]:


'''Phone sales pie graphs for each month'''

phone_sales_pie = df[['Rep','June Phone Sales','July Phone Sales','August Phone Sales']].set_index('Rep').plot(kind='pie',
                                                                                                          layout=(1,3),
                                                                                                          subplots=True,
                                                                                                          figsize=(15,7),
                                                                                                          legend=False,
                                                                                                          title='Slice of the Phone Sales Pie'
                                                                                                               )
plt.savefig('Slice of the Phone Sales Pie.png', dpi=300, bbox_inches='tight')  
plt.show()

'''Top performers in phone sales each month'''
june_phone_winners = df[df['June Phone Sales']>100].set_index('Rep')['June Phone Sales']
july_phone_winners = df[df['July Phone Sales']>100].set_index('Rep')['July Phone Sales']
august_phone_winners = df[df['August Phone Sales']>100].set_index('Rep')['August Phone Sales']


analysis_2 = '''We can break down each consultant's sales portion of the sales metrics per month to get a better idea of month to month performance.
Although I led the store overall, my phone sales were not the best every month. I had great performance in June but in July my performance struggled.
I can speak for myself by saying July's outcome gave me a reason to refocus and prioritize phone sales with intentional intensity, thus finishing August with a better performance than in June.
July was YR's weakest phone sales performance as well but he was over 100% for all 3 months. Besides us, there was no one else who finished above 100% for more than 1 month out of the 3.
Half of the team needs individual assessments on what strategy or mindset they could leverage from the months when they did well.
The other half need personalized coaching and upskilling to build the confidence necessary to close.\n'''
word_processor(analysis_2)
print('---Top performers in June:\n', june_phone_winners, '\n---Top performers in July:\n', july_phone_winners, '\n---Top performers in August:\n', august_phone_winners)


# In[12]:


'''Internet sales pie graphs for each month'''
internet_sales_pie = df[['Rep','June Internet Sales','July Internet Sales','August Internet Sales']].set_index('Rep').plot(kind='pie',
                                                                                                          layout=(1,3),
                                                                                                          subplots=True,
                                                                                                          figsize=(15,7),
                                                                                                          legend=False,
                                                                                                          title='Slice of the Internet Sales Pie'
                                                                                                          )
plt.savefig('Slice of the Internet Sales Pie.png', dpi=300, bbox_inches='tight')
plt.show()

june_internet_winners = df[df['June Internet Sales']>100].set_index('Rep')['June Internet Sales']
july_internet_winners = df[df['July Internet Sales']>100].set_index('Rep')['July Internet Sales']
august_internet_winners = df[df['August Internet Sales']>100].set_index('Rep')['August Internet Sales']

analysis_3 = '''In internet sales, I had a phenomenal month in June and a strong month in July.
In August, as evidenced by the pie graph, I tied for first place with ML and ZR, accounting for almost 2/3 of the sales distribution.
However, no one had over 78% attainment for internet sales in August. In this case, coming in first place didn't equate to success for anyone or the team as a whole.
As a matter of fact, I was the only person who surpassed 100% to goal twice and only YR and TI surpassed 100% one time each.
These numbers indicate that internet exhibits the biggest room for improvement. 
Upskilling for the team is imperative and a strategic approach to positioning internet should be mapped out and implemented by leadership.'''
word_processor(analysis_3)
print('---Top performers in June:\n',june_internet_winners,'\n---Top performers in July:\n',july_internet_winners,'\n---Top performers in August:\n',august_internet_winners)


# In[13]:


'''Create box plots to get the statistical values for the 3 month average columns'''
mo_avg = df[['Rep','3 Month Average Phone Sales','3 Month Average Internet Sales','3 Month Average Overall Sales']]
mo_box = mo_avg.set_index('Rep').plot(kind='box',
                                          layout=(1,3),
                                          subplots=True,
                                          figsize=(15,7),
                                          legend=True,
                                          title='Statistical Values for 3 Month Average Performance'
                                         )
plt.savefig('Statistical Values for 3 Month Average Performance.png', dpi=300, bbox_inches='tight')
plt.show()

'''Draw a conclusion from the box chart that ties in with the analysis from previous graphs'''
analysis_4 = '''My experience in sales has shown me that it is rare for an entire team of more than five people to have everyone achieve over 100% to goal in every metric for an entire quarter.
Ideally, a median overall attainment of 100% to goal or better and a lower quartile of 80% or better is indicative of a high performing team.
A mean of over 100% may be good but it could also be heavily skewed by a relatively few top performers who over-indexed astronomically while the majority of the team's performance was subpar.\n
\nThe median overall attainment for this team sits at about 90%, implying that there is potential for success but also a significant need for improvement.
YR and I were essentially carrying the team and that is not how a group meets revenue targets and positively impacts the bottom line of the company.
The median for average phone sales across the 3 months sat between 80-90 percent. This team was ok at selling phones but ok doesn't cut it. 
YR was the max and I was the only other person above the upper quartile.
The median for internet sales sat between 70-80 percent. This confirms my assessment that internet is where the team needs the most help and should be a primary focus of effort from leadership.
I was the max for internet sales and the sole person to have a strong performance. The next person behind me didn't even reach 90%.'''
word_processor(analysis_4)


# In[14]:


'''Discussion section of report'''
Discussion = '''Often in sales, inexperienced and under-performing salespeople will attribute their inability to meet goals consistently to external factors that they can't control.
Some examples are: "The product is too expensive." "The economy is bad." "Everyone I talk to says they don't want this."
These reasons are truly out of the salesperson's control and in some cases may be valid.
But if there is more than one person on the team who is performing well and doing it ethically, then these excuses hold less weight.
There are specific controllable factors that can be attributed to undesirable performance.
However, these factors are not just limited to the consultant. Leadership has a pivotal role to play in controlling the controllables.
The factors are as follows:\n'''
d_1 = '''1. Knowledge. Consultants may not understand the product they are selling well enough to convey its value in an effective manner.
Staying current with the product line-up and doing regular knowledge checks are important.\n'''
d_2 = '''2. Confidence. Confidence is gained with knowledge but in some cases, even knowledgeable consultants lack the fortitude to rebut a "no" in a way that may influence customer's to change their minds.
This usually stems from a lack of experience in sales, a lack of understanding how to leverage one's own personality traits, or a lack of understanding other personality types besides their own.\n'''
d_3 = '''3. Mindset. Let us not forget that sales is an inherently human occupation. There is a reason why people still choose to talk to a salesperson instead of purchasing something online.
Under-performing representatives could be dealing with something at home that is affecting their mindsets. They could be dealing with burnout and need time to reset and recalibrate.
They may even need to reassess whether or not sales is what they want to do. This is why one-on-one meetings with leadership are necessary.\n'''
d_4 = '''4. Support. In telecommunications and the technology sector as a whole, the only real constant is change. Product line-ups are dynamic and continuously evolving.
In telecom, the competition between carriers is fierce so promotions vary and change even faster than the products.
It may be the consultant's job to stay on top of these things but it is up to leadership to offer the guidance and structure to maintain alignment across the entire team.
Just like a sports coach, being able to see the playing field from the sideline while the players are busy playing is what makes strong leadership important.'''

word_processor(Discussion)
word_processor(d_1)
word_processor(d_2)
word_processor(d_3)
word_processor(d_4)


# In[15]:


'''Conclusion section of report'''
heading_co = '''CONCLUSION'''
Conclusion = '''Considering what I shared in the discussion section of this report, there are actionable steps to take that could turn the performance of my former team around.
An effective leader would analyze the data and come to the same or similar conclusions as what I am about to share.
Whether or not they analyze the data as holistically as I have done in this report is not as relevant as whether or not they are able to draw useful insights that lead to action.
The most notable insights that I gathered from this analysis are:\n'''

i_1 = '''-YR and I led the team in sales for the 3 month period. I was successful in all key metrics but YR outperformed me in phone sales.'''
i_2 = '''-Internet sales shows the most need for improvement. There are some underlying concerns with internet that need to be addressed.'''
i_3 = '''-The mediocre performance for phone sales attainment for the team may be attributable to behaviors rather than lack of skill.'''
i_4 = '''-AB and EG were at the bottom of the metrics and need the most attention to bring the performance of the team to an acceptable level.'''

heading_st = '''Strategy'''
Strategy = '''With the insights listed above in mind, I have organized a strategy for success that would undoubtedly deliver results when implemented.'''
s_1 = '''1. Leverage the top performers. I often took it upon myself to help my peers when I could or when they asked. But it wasn't always a priority because, quite frankly, it wasn't my job.
From what I noticed, YR had the same mentality. He was open to help but didn't always prioritize it because the time and focus applied to coaching would take away from his main job of selling.
Leadership should have encouraged us to share best practices during weekly meetings and incentivized us to assist with coaching.
This would also be beneficial in preparing top performers for leadership if they want it. Being able to sell doesn't automatically qualify someone to lead.
It would be supremely more effective if differential pay was on the table. There's nothing worse for a salesperson than not being able to sell because he/she has to hold someone else's hand so to speak.
Paying a top performer for going out of their way to take on leadership tasks is fair.'''
s_2 = '''2. Create a lesson plan to review the capabilities, plan tiers, benefits, and use-cases for the internet options. 
This works best in a team setting so that everyone can benefit from the questions asked by one of their peers.
The lesson plan could be designed for one meeting or multiple, with the latter being more practical from a time management perspective as well as allowing for the team to digest the information without being overwhelmed.
That may have been the cause for the lack of knowledge in the first place. 
Also, since I was the only one who had success selling internet for this time period, my input of best practices would be an asset.'''
s_3 = '''3. Identify what may be going on with each consultant during one-on-one sessions. Since phone sales may have been a result of behaviors, there may be underlying issues that led to the behaviors that aren't immediately noticeable.
This approach is intentionally more direct and personal. Figuring out what may be preventing the consultants from that extra 10-15 percent of attainment and addressing it would improve individual results.
YR had a stellar performance with phone sales so his input on best practices would be extremely helpful for the team overall.'''
s_4 = '''4. AB and EG were the newest additions to the team and they were both new to sales. Their performance was undoubtedly a result of inexperience.
Having them shadow YR and I at least once per week over the next month or quarter would give them a chance to absorb some best practices firsthand.
They could pick up on some talk tracks and get a real-time example of what a productive interaction looks like.
This is an extension of strategy 1 with a more targeted approach. One of the most useful management theories that I learned from my college experience is "The Theory of Constraints" by Eliyahu M. Goldratt.
In a nutshell, this theory posits that strengthening the least performing aspect of a process, or in this case, a team, would strengthen the entire team in the same way that reinforcing the weakest link on a chain strengthens the chain as a whole.
AB and EG needed the most help, thus requiring the most attention from leadership by default.'''

word_processor(heading_co)
word_processor(Conclusion)
word_processor(i_1)
word_processor(i_2)
word_processor(i_3)
word_processor(i_4)
word_processor(heading_st)
word_processor(Strategy)
word_processor(s_1)
word_processor(s_2)
word_processor(s_3)
word_processor(s_4)

