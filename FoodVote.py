import pymysql

conn = pymysql.connect(
    host='192.168.32.77',
    user='testuser',        # 사용자 계정
    password='test1234',
    database='testdb',  # 연결할 DB (없어도 무관)
)

try: 
    with conn.cursor() as cur:
        
        cur.execute("DROP TABLE IF EXISTS FOODTYPE")
        cur.execute("CREATE TABLE FOODTYPE (\
                        NUM INT PRIMARY KEY AUTO_INCREMENT,\
                        TYPENAME VARCHAR(20),\
                        VOTE INT DEFAULT 0,\
                        UNIQUE KEY FOODTYPE_NAME(TYPENAME)\
                    )")
        data = [('한식'), ('중식'), ('일식'), ('양식')]
        cur.executemany("INSERT INTO FOODTYPE (TYPENAME) VALUES (%s)", data)
        
        while True:
            print("★좋아하는 음식 종류 설문 조사★")
            print("1. 설문 참여하기")
            print("2. 설문 현황보기")
            print("0. 종료")
            option = int(input("선택: "))
            
            if option == 1:
                cur.execute("SELECT NUM, TYPENAME FROM FOODTYPE ORDER BY NUM ASC")
                for row in cur.fetchall():
                    print(f"{row[0]}. {row[1]}")
                print("0. 기타(직접 입력)")
                choice = int(input("선택: "))
                if choice != 0: cur.execute("UPDATE FOODTYPE SET VOTE=VOTE+1 WHERE NUM={0}".format(choice))
                else: 
                    newfood = input("음식 종류 입력: ")
                    cur.execute("INSERT INTO FOODTYPE (TYPENAME, VOTE) VALUES ('{0}', 1)".format(newfood))
                    
                print("설문 완료")
            elif option == 2:
                cur.execute("SELECT * FROM FOODTYPE")
                for row in cur.fetchall(): print("{0}. {1} ===> {2}표".format(row[0], row[1], row[2]))
            elif option == 0: 
                print("설문을 종료합니다.")
                cur.execute("COMMIT")
                break
finally: conn.close()
