# def iseven(n):
#     rem = n%2
#     if n==0:
#         return True
#     else:
#         return False
    
# if __name__ == "__main__" :
#     n =100
#     if iseven(n):
#         print("true")
#     else:
#         print("false")   


# n =10
# if n&2==print("true") and print("false")

# def mul(n):
#     for i in range(1,11):
#         print(f"{n}x{i}={n*i}")
    
    
# if __name__ == "__main__":
#     n=10
#     mul(n)    

# def summ(n):
#     sum = 0
#     for i in range(0,n):
#         sum = sum +i
#         print(sum)
        
# if __name__ == "__main__" :
#     n = 10
#     summ(n)       


# def sos(n):
#     for i in range(1,n+1):
#         a = i*i
#         print(a)
#         for j in range(a):
#             print(j)
        
            
            
# if __name__ == "__main__" :
#      n = 10
#      sos(n)             
# class Solution:
#     def amogh():
#         k=0
#         for i in range(len(nums)):
#             if nums[m+i] ==nums[i]
#             nums[k]=nums[i] 
            
#             i+=1
#         return k        
    
#     s = "".join(char.lower() for char in s if char.isalnum())
    
#     return s == s[::-1]


# def sd(n):
#     s= str(n)
#     a = s[::-1]
#     b= int(a)
#     return b


# if __name__ =="__main__":
#     n=687
#     print(sd(n))    



# def pp(n):
#     if n==0 or n==1:
#         return False
    
#     for i in range(2,n):
#         if n%i == 0:
#             return False
#     return True
        
# if __name__ == "__main__":
#     n=9
#     print(pp(n))        


# def aa(n,m):
#     if n ==1:
#         return m==1
    
#     pow =  1
#     while n<m:
#         pow*=n
#     return pow == m

# if __name__ == "__main__":   
#     print(aa(10,1))


# def va(b,n,m):
#     if (b+n<m) or (b+m<n) or (n+m<b):
#         return False
#     else:
#         return True
    
# if __name__ == "__main__":
#     print(va(1,2,3))    

# def fac(n):
#     if n==1:
#         return 1
#     else:
#         return n * fac(n-1)
    
# if __name__ == "__main__":
#     n=3
#     print(fac(n))    
    
    
# import math

# print(math.lcm(20,28))    


# def gcd(a,b):
#     return a if b==0 else gcd(b, a%b)

# if __name__ == "__main__":
#     print(gcd(20,28))


# def pe(n):
#     sum = 0
#     for i in range(1,n):
#         if n%i==0:
#             sum+=i
#     return sum ==n   
        
        
# if __name__ == "__main__":
#     print(pe(6))        

# nums = [1,2,3,4,5,6,7,8,9,0]
# target = 7
# for i in range(len(nums)):
#     s = target - nums[i]
#     for j in range(i+1,len(nums)):
#         if s == nums[j]:
#             print([i,j])
        
        
# i,j=0,0
# while i<len(s)and j<len(t):
#     if s[i]==t[j]:
#         i+=1
#     j+=1
# return True if i==1 else False       



# nums = [2,7,11,15]
# target = 18

# for i in range(len(nums)):
#     s = target - nums[i]
#     for j in range(i+1,len(nums)):
#         if s == nums[j]:
#             print([i,j])         






# s = "([(])"

# while "{}" in s or "[]" in s or "()"in s:
#     s = s.replace("{}","").replace("[]","").replace("()","")
# print(s =="")    


# prices = [7,1,5,3,6,4]

# def fun(prices):
#     min_price= prices[0]
#     max_profit = 0
#     for price in prices:
#         profit = price-min_price
#         max_profit=max(max_profit,profit)
#         min_price=min(min_price,price)
        
#     return max_profit

# print(fun(prices))    


a = " amogh  ?:<sdvsdv hgoma"

def pal(a):
    a = "".join(char.lower() for char in a if char.isalnum())
    return a==a[::-1]

print(pal(a))