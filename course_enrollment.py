import mysql.connector
class course_enrollment:
    def __init__(self):
       try:
           self.con=mysql.connector.connect(
            user='root',
            password='root',
            host='localhost',
            database='course_enrollment')

           print('connected sucessfully')
       except:
           print('connection failure')

    def enroll(self,name,course,duration,enrollment_date,fee,status):
        try:
            cursor=self.con.cursor()
            query='insert into enrollments(student_name,course_name,duration_months,enrollment_date,fee,status) values(%s,%s,%s,%s,%s,%s)'
            data=(name,course,duration,enrollment_date,fee,status)
            cursor.execute(query,data)
            self.con.commit()
            print('created sucessfully')
        except:
            print('unable to create new record')
    def view(self,status):
        try:
            cursor=self.con.cursor()
            query= 'select*from enrollments where status=%s order by fee desc'
            data=(status,)
            cursor.execute(query,data)
            records=cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print('row error')
        except:
            print('no records found')
    def search(self,search):
        try:
            cursor=self.con.cursor()
            query='select * from enrollments where enrollment_id=%s or course_name like %s or student_name like %s'
            data=(search,)
            cursor.execute(query,data)
            records=cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print('no rows')
        except:
            print('no such value ')
    def update(self,value,id):
        try:
            cursor=self.con.cursor()
            query='update enrollments set status=%s where enrollment_id=%s '
            data=(value,id)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount > 0:
                print('sucess')
            else:
                print('fail')
        except:
            print('update unsucessful')
    def delete(self,id):
        try:
            cursor = self.con.cursor()
            query = 'delete from enrollments where enrollment_id=%s'
            data = (id,)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("Data deleted successfully")
            else:
                print("No record found")
        except:
            print("Failed to delete")


    def summery(self):
        try:
            cursor=self.con.cursor()
            query='select avg(fee),sum(fee) from enrollments'
            cursor.execute(query)
            records=cursor.fetchone()
            if records:
                print('average fee:',records[0])
                print('total fee:',records[1])
            else:
                print('error')
        except:
            print('no records found')

c=course_enrollment()


while(True):
    print('1:enroll student')
    print('2:view all enrollment')
    print('3:search enrollment')
    print('4:update status')
    print('5:delete enrollment')
    print('6:enrollment summery')
    print('7:exit')

    ch=int(input('enter your choice'))

    if ch==1:
        n=input('enter student name')
        co=input('enter course name')
        d=int(input('enter duration'))
        date=input('enter date')
        f=int(input('enter fee'))
        s=input('enter statsu')

        c.enroll(n,co,d,date,f,s)
    elif ch==2:
        s=input('enter status')
        statuses=['active','completed','cancelled']
        if s.lower() in statuses:
            c.view(s)
        else:
            print('unable to view')
    elif ch==3:
        s=input('enter enrollment id or name or course')
        c.search(s)

    elif ch==4:
        status=input('enter status')
        id=int(input('enter enrollment_id'))
        statuses = ['active', 'completed', 'cancelled']
        if status.lower() in  statuses:
            c.update(status,id)
        else:
            print('unable to update')
    elif ch==5:
        id=int(input('enter id to be deleted'))
        c.delete(id)
    elif ch==6:
        print('SUMMERY')
        c.summery()
    elif ch==7:
        exit()
    else:
        print('invalid input')




















