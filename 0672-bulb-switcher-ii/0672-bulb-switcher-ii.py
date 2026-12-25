
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        possible = set()

        for mask in range(16):

           
            count = bin(mask).count('1')

            
            if count > presses or (presses - count) % 2 != 0:
                continue

            bulbs = []

            for i in range(1, n + 1):
                on = 1

                
                if mask & 1:
                    on ^= 1

                
                if mask & 2 and i % 2 == 0:
                    on ^= 1

                
                if mask & 4 and i % 2 == 1:
                    on ^= 1

                
                if mask & 8 and (i - 1) % 3 == 0:
                    on ^= 1

                bulbs.append(on)

            possible.add(tuple(bulbs))

        return len(possible)
