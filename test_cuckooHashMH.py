import pytest
import random
from CuckooHashMH import *


#TESTS TO CONFIRM EXCEPTIONS 

#Confirming that when user passes into non-int values as the CH size, exception is thrown(Type Error) 
#Also, if size is an int, but it is neg or too large, raises exception

def test_exception_size_float():
    # size = float
    with pytest.raises(TypeError):
        CuckooHash(61.3)
        
def test_exception_size_string(): 
    # size = string
    with pytest.raises(TypeError):
        CuckooHash("ten")
        
def test_exception_size_None():     
    # size = None
    with pytest.raises(TypeError):
        CuckooHash(None)
        
def test_exception_size_bool(): 
    # size= bool 
    with pytest.raises(TypeError):
        CuckooHash(True)
        
    with pytest.raises(TypeError):
        CuckooHash(False)
        
def test_exception_size_list(): 
    # list
    with pytest.raises(TypeError):
        CuckooHash([10])
        
def test_exception_size_zero(): 
    # size = zero (too small) 
    with pytest.raises(Exception):
        CuckooHash(0)
        
def test_exception_size_neg():         
    # size = negative
    with pytest.raises(Exception):
        CuckooHash(-5)
        
def test_exception_size_big(): 
    #size = too big
    with pytest.raises(Exception):
        CuckooHash(1000001)
        
#test to confirm exceptions when data is passed in as None
def test_exception_data():
    ch = CuckooHash(10)
    with pytest.raises(ValueError):
        ch.insert("hello", None)

#now tests that confirm exceptions are raised for invalid key arguements 
#BitHash only allows for key to be a string
def test_exception_key_int():
    ch = CuckooHash(10)
    
    #int as the key for each method 
    with pytest.raises(TypeError):
        ch.insert(613, "data")
    with pytest.raises(TypeError):
        ch.search(613)
    with pytest.raises(TypeError):
        ch.delete(613)
        
def test_exception_key_None():
    ch = CuckooHash(10)
        
    #None as the key 
    with pytest.raises(TypeError):
        ch.insert(None, "data")
    with pytest.raises(TypeError):
        ch.search(None)
    with pytest.raises(TypeError): 
        ch.delete(None) 
        
def test_exception_key_bool():
    ch = CuckooHash(10)
    
    #bool as the key 
    with pytest.raises(TypeError):
        ch.insert(True, "data")
    with pytest.raises(TypeError):
        ch.search(False)
    with pytest.raises(TypeError): 
        ch.delete(True) 
        

#making sure dif types work as the data for insert         
def test_various_data_types():
    ch = CuckooHash(10)

    ch.insert("int", 5)
    ch.insert("float", 6.7)
    ch.insert("list", [1,2,3])
    ch.insert("bool", False)

    assert ch.search("int") == 5
    assert ch.search("float") == 6.7
    assert ch.search("list") == [1,2,3]
    assert ch.search("bool") == False
        
        
        
#BASIC TESTS ON METHODS 

#with having nothing inserted, len is zero, and delete and search methods 
#return None, after confirm that the len is still zero 
def test_basic_empty_CH(): 
    ch = CuckooHash(10) 
    
    assert len(ch) == 0
    assert ch.delete("test") == None 
    assert ch.search("test") == None 
    assert len(ch)==0
    
#one insert. it returns True and len becomes 1     
def test_one_insert(): 
    ch = CuckooHash(10) 
    assert len(ch) == 0
    assert ch.insert("test", 5) == True
    assert len(ch) == 1

#insert returns false when trying to add a dup, and len stays as 1 
def test_dup_inserts(): 
    ch = CuckooHash(10) 
    assert ch.insert("test", 11) == True 
    assert ch.insert("test", 12) == False
    assert len(ch) == 1

  
#after insert, original data of that key is still there 
def test_duplicate_does_not_overwrite():
    ch = CuckooHash(10)

    ch.insert("hello", 5)

    assert ch.insert("hello", 999) == False

    assert ch.search("hello") == 5
  

#few inserts, search on existent and non existent keys   
def test_basic_search(): 
    ch = CuckooHash(10) 
    
    ch.insert("amazing!", 50) 
    ch.insert("hooray", 77) 
    
    #search on key that exists in Ch
    assert ch.search("hooray") == 77
    
    #search on key that doesnt exist in ch 
    assert ch.search("not here") == None
    
#few inserts, delete on existent and non existent keys. confirm new len    
def test_basic_delete(): 
    ch = CuckooHash(10) 
    
    ch.insert("amazing!", 50) 
    ch.insert("hooray", 77) 
    
    #existent key 
    assert ch.delete("hooray") == 77
    #non existent key 
    assert ch.delete("not here") == None    
    
    assert len(ch) == 1 
    
#making sure key is actually gone after deletion
def test_delete_then_search():
    ch = CuckooHash(10)
    ch.insert("hooray", 77)
    ch.delete("hooray")
    assert ch.search("hooray") == None
    assert len(ch) == 0  

#deleting same key twice in a row     
def test_double_delete():
    ch = CuckooHash(10)
    ch.insert("hooray", 77)
    assert ch.delete("hooray") == 77
    
    # second delete returns None
    assert ch.delete("hooray") == None
    
    # len doesn't go negative
    assert len(ch) == 0     
    
#after each  inserts, len is correct amount 
def test_len_after_inserts():
    ch = CuckooHash(10)
    for i in range(5):
        ch.insert(str(i), i)
        # after 1st insert len=1, 2nd len=2, etc
        assert len(ch) == i + 1  

#able to reinsert key after deleting it        
def test_reinsert_after_delete():
    ch = CuckooHash(10)

    ch.insert("a", 1)

    ch.delete("a")

    assert ch.insert("a", 2) == True
    assert ch.search("a") == 2
    
#Making sure rebuild works correctly- simple 
def test_boundary_size_one():
    #rly small size, forced to __Rebuild 
    ch = CuckooHash(1)
    assert ch.insert("hi", 5) == True
    assert len(ch) == 1
    
    # should trigger rebuild
    assert ch.insert("bye", 3) == True  
    assert len(ch) ==2 
    
#making sure rebuild works correctly- complex 
def test_rebuild_preserves_data():
    
    #start very small 
    ch = CuckooHash(2)
    
    #dict as the oracle 
    oracle = {}

    #add to key and oracle 
    for i in range(100):
        key = str(i) 
        val = i * 10

        ch.insert(key, val)
        oracle[key] = val
     
     #make sure same length and keys in both match    
    assert len(ch) == 100
    for key in oracle:
        assert ch.search(key) == oracle[key]
        
    
#adding random strings to CH and oracle, making sure they have same length
#and their content matches 
def test_simple_versus_oracle():
    ch = CuckooHash(20) 
    oracle = {} 
    
    for i in range(50): 
        #random int as the input 
        randInsert = random.randint(1, 100000)
        ch.insert(str(randInsert), randInsert) 
        if str(randInsert) not in oracle: 
            oracle[str(randInsert)] = randInsert 
        
        assert len(ch) == len(oracle) 
        
    for key in oracle: 
        assert ch.search(key) == oracle[key] 

        
def test_torture_bigCH(): 
    #starting with a big CH 
    ch = CuckooHash(500)  
    oracle = {}
    
    # build up some initial data first so delete/search have something to work with
    for i in range(20):
        key = str(random.randint(1, 1000))
        val = random.randint(1, 1000)
        ch.insert(key, val)
        if key not in oracle:
            oracle[key] = val
    
    # 10,000 random operations
    for i in range(10000):
        key = str(random.randint(1, 1000))
        val = random.randint(1, 1000)
        
        #roll a dice for which operation
        op = random.randint(1, 3)
        
        #insert 
        if op == 1:  
            ch.insert(key, val)
            if key not in oracle:
                oracle[key] = val
        
        #delete 
        elif op == 2:  
            ch.delete(key)
            if key in oracle:
                del oracle[key]
        
        #search 
        elif op == 3:  
            assert ch.search(key) == oracle.get(key, None)
        
        # after every operation, len should match
        assert len(ch) == len(oracle)
    
    # final check - everything in oracle is findable in CH
    for key in oracle:
        assert ch.search(key) == oracle[key]

#same tests, but now start Ch at smaller size 
def test_torture_smallCH(): 
    
    ch = CuckooHash(1)  # start small to force rebuilds
    oracle = {}
    
    # build up some initial data first so delete/search have something to work with
    for i in range(20):
        key = str(random.randint(1, 1000))
        val = random.randint(1, 1000)
        ch.insert(key, val)
        if key not in oracle:
            oracle[key] = val
    
    # 100 random operations
    for i in range(100):
        key = str(random.randint(1, 1000))
        val = random.randint(1, 1000)
        op = random.randint(1, 3)
        
        if op == 1:  # insert
            ch.insert(key, val)
            if key not in oracle:
                oracle[key] = val
        
        elif op == 2:  # delete
            ch.delete(key)
            if key in oracle:
                del oracle[key]
        
        elif op == 3:  # search
            assert ch.search(key) == oracle.get(key, None)
        
        # after every operation, len should match
        assert len(ch) == len(oracle)
        
        for existing_key in oracle:
            assert ch.search(existing_key) == oracle[existing_key]        
    
    # final check - everything in oracle is findable in CH
    for key in oracle:
        assert ch.search(key) == oracle[key]
        

pytest.main(["-v", "-s", "test_cuckooHashMH.py"])

    









