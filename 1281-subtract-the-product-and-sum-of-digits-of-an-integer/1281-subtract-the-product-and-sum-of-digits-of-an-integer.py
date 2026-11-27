class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        a=str(n)
        product=1
        sum=0
        for i in a:
            product=product*int(i)
            sum=sum+int(i)
        result=product-sum
        return result
        
        