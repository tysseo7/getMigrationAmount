import csv

# Define the file name
file_name = 'b.csv'

# Initialize an empty list to store the rows
ledger_list = []

try:
    # Open the CSV file for reading
    with open(file_name, mode='r', encoding='utf-8') as file:
        # Create a csv reader object
        csv_reader = csv.reader(file)
        
        # Iterate over each row in the csv
        for row in csv_reader:
            # Append the row (which is already a list of strings) to our ledger_list
            ledger_list.append(row)

    # Display the result
    #for entry in ledger_list:
    #    print(entry)

except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found.")

#print(type(ledger_list[0][1]))
#d={1:10,2:30}
#print(d[1])

dd={}
for ll in ledger_list:
  kn=int(ll[1])
  if kn not in dd:
    #print("aaaaaa")
    ltmp=[float(ll[3])]
    dtmp={'date':ll[4],'amount':ltmp}
    dd[kn]=dtmp
  else:
    #print("bbbbbb")
    ltmp=dd[kn]['amount']
    ltmp.append(float(ll[3]))
    dd[kn]['amount']=ltmp



print(len(dd))
dd=dict(sorted(dd.items()))
ii=0
for k in dd:
  print(ii,k,len(dd[k]['amount']))
  ii+=1










'''
import matplotlib.pyplot as plt
all_amounts = []
for k in dd:
    all_amounts.extend(dd[k]['amount'])
plt.figure(figsize=(10, 6))
plt.hist(all_amounts, bins=50, color='orange', edgecolor='black', alpha=0.7)
plt.xlabel('Amount')
plt.ylabel('Frequency')
plt.title('Overall Amount Distribution')
plt.grid(axis='y', alpha=0.3)
plt.show()
'''

import matplotlib.pyplot as plt
# Separate amounts into two groups based on the threshold (5000)
low_amounts = []
high_amounts = []

for k in dd:
    for a in dd[k]['amount']:
        if a < 5000:
            low_amounts.append(a)
        else:
            high_amounts.append(a)

# Visualization: Create two histograms side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Histogram for amounts less than 5000
ax1.hist(low_amounts, bins=50, color='skyblue', edgecolor='black')
ax1.set_title('Amount < 5000')
ax1.set_xlabel('Amount')
ax1.set_ylabel('Frequency')
ax1.grid(axis='y', alpha=0.3)

# Histogram for amounts 5000 or greater
ax2.hist(high_amounts, bins=50, color='orange', edgecolor='black')
ax2.set_title('Amount >= 5000')
ax2.set_xlabel('Amount')
ax2.set_ylabel('Frequency')
ax2.grid(axis='y', alpha=0.3)

# Display charts
plt.tight_layout()
plt.show()

# Print summary for verification
print(f"Count (Amount < 5000): {len(low_amounts)}")
print(f"Count (Amount >= 5000): {len(high_amounts)}")

