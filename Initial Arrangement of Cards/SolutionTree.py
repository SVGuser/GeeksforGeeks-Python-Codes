class Solution:
    def rotation(self, n: int) -> list[int]:
        ans = [0] * n
        
        # Fenwick Tree (1-indexed) initialized with all n slots empty (1)
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] += 1
            nxt = i + (i & -i)
            if nxt <= n:
                bit[nxt] += bit[i]
                
        def add(idx: int, val: int) -> None:
            while idx <= n:
                bit[idx] += val
                idx += idx & -idx
                
        # Binary lifting to find the 1-based index of the k-th empty slot in O(log n)
        max_bit = 1 << (n.bit_length() - 1)
        def find_kth(k: int) -> int:
            idx = 0
            step = max_bit
            while step > 0:
                if idx + step <= n and bit[idx + step] < k:
                    k -= bit[idx + step]
                    idx += step
                step >>= 1
            return idx + 1

        curr = 0  # 0-based rank among currently available empty slots
        for k in range(1, n + 1):
            rem = n - k + 1
            curr = (curr + k) % rem
            
            # Find the (curr + 1)-th empty slot
            pos = find_kth(curr + 1)
            ans[pos - 1] = k
            
            # Mark this slot as occupied
            add(pos, -1)
            
        return ans
