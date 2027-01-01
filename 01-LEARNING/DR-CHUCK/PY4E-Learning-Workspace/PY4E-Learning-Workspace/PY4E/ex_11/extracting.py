import re 

s = 'A message from csev@umich.edu to cwen@iupui.edu about meeting @2PM'
# We are using a two char sequence that matches a non whitespace char (\S) followed by an @ sign, followed by another non whitespace char sequence.
# The r we used at the start there, before our reg tells python to interpret our reg as a raw string and not treat abcklashes as escape char like /n - new line
lst = re.findall(r'\S+@\S+', s)
print(lst)

