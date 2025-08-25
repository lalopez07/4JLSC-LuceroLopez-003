class complejo:
    def __init__(self, real=0, imaginario=0):
        self.real = real
        self.imaginario = imaginario 
def main():

    p = complejo()
    q = complejo()

    q.real = 4
    p.imaginario = 10

    q.real = -4
    q.imaginario = 1
    

    print("p = {} + {}i".format(p.real, p.imaginario))
    print("q = {} + {}i".format(q.real, q.imaginario))
if __name__ =="__main__":
    main()
