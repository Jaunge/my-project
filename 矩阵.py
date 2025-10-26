class Maxtris:
    def __init__(self,data):#读取矩阵
        if self.rows>0:
            row_len = len(data[0])
            if not all(len(row)== row_len for row in data):
                raise ValueError("矩阵长度不同")
        self.data=data
        self.rows=len(data)
        self.cols=len(data[0]) if data else 0#len返回的值一定是非负数，所以先判断是不是有效列表再赋值，这样当data=[]的时候会输出self.cpls=0
    def __add__(self,new):
        if self.rows!= new.rows or self.cols!= new.cols :
            raise ValueError("维度错误")
        result=[[self.data[i][j]+new.data[i][j] for j in range(self.cols)] for i in range(self.rows)]#经历每一列后经历每一行
        return Maxtris(result)
    def __sub__(self,new):#原理同上
        if self.rows!= new.rows or self.cols!= new.cols :
            raise ValueError("维度错误")
        result=[[self.data[i][j]-new.data[i][j] for j in range(self.cols)] for i in range(self.rows)]
        return Maxtris(result)
    def __mul__(self,new):
        if self.cols!=new.rows :
            raise ValueError("维度错误,行数与列数不同")
        result=[[0 for _ in range(new.cols)]for _ in range(self.rows)]#创建有界矩阵
        for i in range(self.rows):#原本的每一行，i是行数
            for j in range(new.cols):#每一列，j是新矩阵的列数
                for k in range (self.cols):#k是新矩阵的列数
                    result[i][j]+=self.data[i][k]*new.data[k][j]#矩阵相乘，因为一开始矩阵是0，所以需要+=
        return Maxtris(result)#将转换后的矩阵保存，供后续使用
    def transpose(self):#转置
        result=[[self.data[j][i] for j in range(self.rows)]for i in range(self.cols)]#把行与列通过颠倒的方式倒置
        return Maxtris(result)
    def __str__(self):#打印矩阵
        lines = []
        for row in self.data:
            line = "[" + " ".join(f"{x:8.2f}" for x in row) + "]"
            lines.append(line)
        return "\n".join(lines)
class SquareMatrix (Maxtris):
    def __init__(self, data):
        super().__init__(data)#继承主类
        if self.cols!=self.rows:
            raise ValueError("不是方阵，无法进行")
    def trace(self):
        trace_value=0
        for i in range(self.cols):
            trace_value+=self.data[i][i]#对角线相加，从0开始加
        return trace_value
    def is_symmetric(self):
        for i in range(self.cols):
            for j in range(i+1,self.rows):#直接对比上下三角，不重复对比，如（1,0）与（0,1）只对比一次
                if self.data[i][j]!=self.data[j][i] :#充分条件，只要有一个不能成立就False，可以避免多情况讨论
                    return False
        return True
    



    #进阶加减法
    #def addANDsum(self,new,op):
        if self.rows!= new.rows or self.cols!= new.cols :
            raise ValueError("维度错误")
        result = [[op(self.data[i][j], new.data[i][j]) for j in range(self.cols)]for i in range(self.rows)]#op括号的元素相当于下文的a,b
        return Maxtris(result)
    #def add(self,new):
        return self.addANDsum(new,lambda a,b:a+b)
    #def add(self,new):
        return self.addANDsum(new,lambda a,b:a-b)