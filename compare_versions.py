"""
Given two version strings, version1 and version2, compare them. A version string consists of revisions separated by dots '.'. The value of the revision is its integer conversion ignoring leading zeros.

To compare version strings, compare their revision values in left-to-right order. If one of the version strings has fewer revisions, treat the missing revision values as 0.

Return the following:

If version1 < version2, return -1.
If version1 > version2, return 1.
Otherwise, return 0.
"""


def compareVersion(version1: str, version2: str) -> int:
        ver1 = version1.split('.')
        len1 = len(ver1)
        ver2 = version2.split('.')
        len2 = len(ver2)

        if len2 < len1:
             while len1> len2:
                  ver2.append(0)
                  len1 -= 1
        
        elif len2> len1:
             while len2> len1:
                  ver1.append(0)
                  len2-=1 
            #  ver1.append(0, (len2-len1))
        print(ver1[-1])
        print(ver2[-1])
    
        # for v1 in ver1:
        #      for v2 in ver2:

        for i in range(len(ver1)):
             if int(ver1[i])!= int(ver2[i]):
                  if int(ver1[i]) > int(ver2[i]):
                       return 1
                  elif int(ver1[i]) < int(ver2[i]):
                       return -1
        
        return 0
        
        ver1 = int(ver1[-1])
        ver2 = int(ver2[-1])
        if ver1 < ver2:
            # print(ver1[-1])
            return -1
        elif ver1 > ver2:
            return 1
        else:
            return 0
        
print(compareVersion(version1 = "1.0", version2 = "1.0.0"))

# output = -1