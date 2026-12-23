def min_and_max(nums):
  if not nums:  # Handles an empty list safely
    return []

  minimum = nums[0]
  maximum = nums[0]

  for num in nums:
    if num > maximum:
      maximum = num
    if num < minimum:
      minimum = num

  return [minimum, maximum]
