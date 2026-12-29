# Module 06.2 - Strings: String Methods

## EXERCISE 73 - Cleaning Data
raw_data = "   ###Python Developer###   "
raw_data.strip().strip('#').lower()
# 'python developer'
# Answer: Yes and No. For use lower in this case, it does not matter. But to strip '#', there cannot be any leading extra whitespaces, becase, if they are, then these hashes are not leading.
