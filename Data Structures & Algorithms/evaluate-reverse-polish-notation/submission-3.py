class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]

        for i in tokens:
            if i not in ["+","-","*","/"]:
                stack.append(int(i))
            else:
                v1=stack.pop(-1)
                v2=stack.pop(-1)

                if i=="+":
                    stack.append(v1+v2)
                elif i=="-":
                    stack.append(v2-v1)
                elif i=="*":
                    stack.append(v1*v2)
                else:
                    stack.append(int(v2/v1))
        return stack[-1]
