from BitHash import *

""" CuckooHash is a type of Hash table data strucutrue that uses 2 hash tables 
and 2 hash functions 
and uses "evictions" to avoid collisions. 

3 public methods 
1. search- always O(1) lookup time because there are only 2 possible 
locations for the key to be 
2. delete- always O(1). again, there are only 2 possible locations of where the
target key can be 
3. insertion - expected  O(1), but worst case can trigger rehashing/resizing. 
This is what makes Cuckoo Hashes probabilistic bc insertion behavior depends 
on the hash functions and probability of cycles

__Rebuild is private helper method that resets the BitHash functions and 
grows the two arrays. 
__str__ method __len__() 

""" 
class CuckooHash(object): 
    
    def __init__(self,size):  
        
        # size must be an integer (have to add the bool check bc I learnt from testing
        #that bools are consindered an int!) 
        if not isinstance(size, int) or isinstance(size, bool):
            raise TypeError("Size must be an integer")        
        
        #exceptions thrown for invalid size inputs 
        if size <= 0: 
            raise Exception("Size must be greater than zero")  
        elif size > 1000000: 
            raise Exception("Size must be less than or equal to 1,000,000")  
        
        #once size is valid - assign to instance variable
        self.__size = size 
        
        #tracker of how many keys are in the CH, updated after succesful insertion 
        #variavle used to know when to grow the arrays 
        self.__numKeys = 0 
        
        #initialize both CH tables 
        self.__CH1 = [None] * self.__size 
        self.__CH2 = [None] * self.__size 
        
    
    #search is a method that looks if a specific key,k, is in the CH 
    # if found - it returns the data associated with the key
    #otherwise, it returns None 
    #Search is always O(1) 
    def search(self, k):
        
        #hash the key once % self.__size to find 1st potential position of 
        #the target key in CH1 
        val1= BitHash(s=k, hashFuncNum = 1)%self.__size 
        
        
        #is that the key in CH1? if yes- return its data 
        if self.__CH1[val1] is not None and self.__CH1[val1][0] ==k: 
            return self.__CH1[val1][1]
        
        #if the target k is not found in CH1, rehash the key 
        #using 2nd hash function and check if at that position in CH2, is that 
        #key found- if yes return the data
        val2=  BitHash(s=k, hashFuncNum =2) % self.__size 
        if self.__CH2[val2] is not None and self.__CH2[val2][0] ==k: 
            return self.__CH2[val2][1]        
        
        #the key was not found in either CH table, so return None 
        return None  
    
    
    # Remove the element from the hash table whose key is k   
    #Upon deletion it returns the data associated with the key. if the 
    #key is not found then it returns None 
    #delete is always O(1) 
    def delete(self, k): 
        
        ans = None 
        
        #both potential hash values / what position in the CH, the key could be
        val1= BitHash(s=k, hashFuncNum = 1)%self.__size 
        val2=  BitHash(s=k, hashFuncNum = 2) % self.__size 
        
        #if the target key is found in CH1 
        if self.__CH1[val1] is not None and self.__CH1[val1][0] ==k: 
            
            #set ans to be the key's data 
            ans = self.__CH1[val1][1]
            
            #set that position in the CH to be None (deletion) 
            self.__CH1[val1]= None 
        
        
        #otherwise,check the 2nd hash value 
        #if found in that position... 
        elif self.__CH2[val2] is not None and self.__CH2[val2][0] ==k: 
            
            #set ans to be the key's data 
            ans = self.__CH2[val2][1] 
            
            #set that position in the CH to be None (deletion) 
            self.__CH2[val2]= None 
        
        #decrement num keys if a deletion happens 
        if ans is not None: 
            self.__numKeys -=1 
            
            #return the deleted keys data 
            return ans 
      
        
        #if no deletion occured- return None 
        return None  
    
    
    # insert key/data if the key isn't already in the table
    # return False if the key is already in the table, True otherwise    
    def insert(self, key, data): 
        
        #raise exception if data is not valid, bitHash class does this for the key 
        #this is important bc if CH stores data that is None, it'll be confusing 
        #for what gets returned in search and delete 
        if data is None:
            raise ValueError("Data cannot be None")
    
        
        #prior to insertion check if need to grow the arrays. 
        #threshold is if the CH's are combined for 50% full
        # self.__numKeys >= self.__size means the structure is half full.
        if self.__numKeys >= self.__size: 
            
            #helper method that resets the bitHash and grows the array sizes 
            self.__Rebuild() 
        
        
        #if key is already in CH then return false 
        if self.search(key) is not None: 
            return False 
        
        #set variable to the initial target pair to be inserted 
        cur = (key, data) 
        
        #variable needed to flag when caught in cycle. counts how many evictions
        count = 0         
        
        #infinite loop- only exits once it hits return True- ie succesful insert 
        while True: 
            
            #find the hash value of the cur key 
            val1= BitHash(s=cur[0], hashFuncNum = 1)%self.__size 
            
            #is that position empty? 
            if self.__CH1[val1] is None:
                
                #if so- set cur to that spot in CH1, increment num keys, return True 
                self.__CH1[val1] = cur 
                self.__numKeys += 1 
                return True 
            
            #else, if self.__CH1[val1] is not None, 
            #meaning its occupied and need to evict 
            else:
                
                #variable to store the evicted key data pair 
                evicted = self.__CH1[val1] 
                
                #set the cur/the new key data pair into that position 
                self.__CH1[val1] = cur 
                
                #now the current pair that needs to be inserted is the evicted 
                #value from CH1
                cur = evicted 
                
                #add 1 to the eviction count, now attempt 
                #to insert the evicted pair into CH2              
                count += 1 
                
            
            #find the hash val of the cur key for CH2 
            val2= BitHash(s=cur[0], hashFuncNum = 2)%self.__size 
            
            #if its empty- then insert the evicted pair there, increment numKeys, 
            #return True 
            if self.__CH2[val2] is None:
                self.__CH2[val2] = cur 
                self.__numKeys += 1 
                return True  
            
            #else, it's occupied- we now need to evict that pair 
            else: 
                
                #store the value of the pair that is going to be evicted 
                evicted = self.__CH2[val2] 
                
                #set the old evicted pair into its new position 
                self.__CH2[val2] = cur 
                
                #now the new evicted pair becomes cur and the one that needs to 
                #be inserted 
                cur = evicted 
                
                #add 1 to the eviction count, and start the loop again, attempting 
                #to insert the evicted pair into CH1 
                count += 1                 
            
        
            #still inside the loop - 
            #if there were 50 evictions= likely caught in cycle, then call rebuild
            #method. 
            #passing in False so it does not grow the arrays bc I felt that my 
            #grow threshold is sensitive enough (only needs to be half) so 
            #if there are 50 evictions, it's likely caught in a cycle unrelated to 
            #the fullness of the arrays 
            #also pass in cur (the evicted pair) so that it gets included into the rebuilt arrays 
            if count == 50: 
                self.__Rebuild(False, cur) 
                return True 
    
    
    #private method that changes the hash and grow both arrays when they get too full 
    #called from insertion method in order to prevent/fix issue of cycles 
    #accepts parameters on whether it wants the arrays to grow or not 
    #and to include the current evicted value to be included into the rebuilt CH 
    def __Rebuild(self, grow = True, evictedCur= None): 
        
        #first, change the hash functions (method from BitHash.py) 
        ResetBitHash()
        
        #list to collect all pairs in CH1 and CH2 
        pairs = [] 
        
        #collect key, data pairs from CH1
        for p in self.__CH1: 
            if p is not None: 
                pairs.append(p) 
        
        #collect key, data pairs from CH2    
        for d in self.__CH2: 
            if d is not None: 
                pairs.append(d) 
        
        #if evicted variable passed in, then add it to the list of pairs        
        if evictedCur is not None: 
            pairs.append(evictedCur) 
    
        #if calling this method bc arrays are too full, then 
        #create a new cuckoohash object with CH arrays that are double the size 
        #to reduce load factor and future collisions
        if grow == True:       
            other = CuckooHash(self.__size *2) 
            
        #if calling this method bc got caught in cycle, unrelated to fullness 
        #of arrays, then create new CH object that is the same size 
        else: 
            other = CuckooHash(self.__size) 
        
        #insert all the pairs into other 
        for t in pairs: 
            other.insert(t[0], t[1])  
         
        #now set all of self's attributes to be that of others bc other contains 
        #the updated values 
        self.__CH1 = other.__CH1 
        self.__CH2 = other.__CH2 
        self.__numKeys = other.__numKeys 
        self.__size = other.__size 

    
    #method that converts CH tables into readable string         
    def __str__(self): 
        ans = "Cuckoo Hash Table #1: [" 
        
        #collect all tuples stored in CH1 
        for i in range(self.__size):
            if self.__CH1[i] is not None: 
                ans += str(self.__CH1[i]) + "  "
        ans += "]"
        
        #collects all tuples stored in CH2 
        ans +=  "\nCuckoo Hash Table #2: [" 
        for i in range(self.__size):
            if self.__CH2[i] is not None: 
                ans += str(self.__CH2[i]) + "  "
        ans += "]"        
        
        return ans
    
    def __len__(self): 
        return self.__numKeys  
        
#eyeball testing    
def __main(): 
    test = CuckooHash(25) 
    test.insert("hi",6)
    test.insert("miriam", 93) 
    test.insert("yay", 5)
    test.insert("hooray", 4)
    test.insert("I Love CS", 1) 
    test.insert("Bible", 613) 
    test.insert("Basketball", 11) 
    test.insert("Zebra", 13) 
    test.insert("Coding", 12)
    test.insert("Python", 2)
    test.insert("Java", 7)
    test.insert("computer", 100)
    test.insert("cuckoo", 67)
    print(len(test)) 
    print(test)
    
    
    x= test.search("miriam") 
    print(x)
    d= test.delete("yelli") 
    print(d)
    m= test.delete("hi")
    print(m)
    print(len(test))
    print(test)
    
    
        
if __name__ == '__main__':
    __main()       