with open('famous_data/act_2.py', 'rb') as f:
    data = f.read()

# The issue: 2',?  should be 2'?,
# "Terminator 2',? [" -> "Terminator 2'?, ["
# Actually the issue is a missing comma between the question mark and the list
# "Terminator 2',?" ["Robert..." 
# should be "Terminator 2'?", ["Robert..."
# So '2\',? ["' should become '2\'?", ["'

old = b"2',?\" ["
new = b"2'?\", ["
data = data.replace(old, new)

with open('famous_data/act_2.py', 'wb') as f:
    f.write(data)
print('Fixed!')
