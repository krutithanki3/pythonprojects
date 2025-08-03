#IT25B63
fail=0 #count fail subject
fm=0 # count failing  marks 
sub1=int(input("enter the marks of first subjects"))
if sub1<40:
	fail=fail+1
	fm=fm+(40-sub1)
sub2=int(input("enter the marks of second subjects"))
if sub2<40:
	fail=fail+1
	fm=fm+(40-sub2)
sub3=int(input("enter the marks of third subjects"))
if sub3<40:
	fail=fail+1
	fm=fm+(40-sub3)
sub4=int(input("enter the marks of fourth subjects"))
if sub4<40:
	fail=fail+1
	fm=fm+(40-sub4)
sub5=int(input("enter the marks of fifth subjects"))
if sub5<40:
	fail=fail+1
	fm=fm+(40-sub5)

print("Fail Subject", fail)
print("Failing Marks",fm)

if fail<=2:
	if fm<=7:
		total=sub1+sub2+sub3+sub4+sub5
		print(total)
		per=(total*100)/500
		print(per)
		if per>90:
		 	print("a")
		if per>=75 and per<=89:
			print("B")
		if per>60 and per<=74:
			print("c")
		if per>=40 and per<=59:
			print("D")
		if per<40:
			print("E")
		if fm>0:
			print(f"Pass with Grace of {fm} Marks")

	else:
		print("student is fail")
else:
	print("student is fail in more then 2 subjects")