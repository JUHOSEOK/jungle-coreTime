class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        start = nums[0]
        value = 0

        for i in range(1, len(nums)):
            if nums[i] > start:
                # 현재값이 전값보다 크다면(중복이아니라면)

                start = nums[i]
                # 전값을 갱신시키고
                value += 1
                # 마지막에 넣을 인덱스번호 증가
                nums[value] = nums[i]

        return value + 1
        # 0번인덱스의 값도 세주기 위해 + 1

