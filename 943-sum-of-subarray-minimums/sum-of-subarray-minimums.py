
class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        MOD = 10**9 + 7

        prev = [-1] * n
        nxt = [n] * n
        st = []

        # Previous Smaller Element
        for i in range(n):
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            if st:
                prev[i] = st[-1]

            st.append(i)

        # Next Smaller Element
        st = []

        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] > arr[i]:
                st.pop()

            if st:
                nxt[i] = st[-1]

            st.append(i)

        # Calculate contribution
        total = 0

        for i in range(n):
            left = i - prev[i]
            right = nxt[i] - i

            total += arr[i] * left * right

        return total % MOD
