# f=open('demo','r')      #demo file is in same package with the python file, so we only give file name.
# for i in f:
#     print(i)

f=open('D:/Azeem/python_basics/home_ass--3/demo1','r')
#           so if thr file is in different package we need to copy/paste the file path
for i in f:
    print(i,end="")