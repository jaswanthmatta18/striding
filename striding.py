Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #striding
>>> a="data science"
>>> a[::]
'data science'
>>> a[::1]
'data science'
>>> a[::3]
'dacn'
>>> b="machine learning"
>>> b[::4]
'miln'
>>> b[3:9]
'hine l'
>>> b[::6]
'men'
>>> b[::9]
'me'
>>> a[::7]
'di'
>>> b[::7]
'm n'
>>> b[::2]
'mcielann'
>>> b[5:]
'ne learning'
b[::4]
'miln'
b[::8]
'ml'
a="cloud computing"
a[1:7:2]
'lu '
a[2:14:3]
'o mt'
a[5:10:2]
' op'
a[3:12:4]
'uot'
#negative striding
a="python course"
a[-1:-8:-3]
'eu '
a[-2:-12:-4]
'sch'
a[-4:-13:-5]
'uo'
a[::1]
'python course'
a[::-1]
'esruoc nohtyp'
a[8:3:2]
''
a[3:8:2]
'hnc'
a[-6:-2:-1]
''
