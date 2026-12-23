# DO NOT MODIFY THE COUCH CLASS
class Couch:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.width * self.length


##########################################
#       Add your new classes here!       #
# (Make sure not to accidentally indent) #
##########################################

class SleeperSofa(Couch):
    def __init__(self, length, width):
        super().__init__(length, width)
        self.folded_out = False
        self.sheets = None

    def convert(self): 
        if self.folded_out == False:
            self.folded_out = True
            self.width = self.width * 2
        else:
            self.folded_out = False
            self. width = self.width // 2

    def put_on_sheets (self,sheets):
        if self. folded_out == True and self.sheets is None:
            self.sheets = sheets

    def remove_sheets(self):
        self.sheets = None

class Sheets:
    def __init__(self, material="cotton"):
        self.material = material 


# need to make a sheet class, material is cotton inless im told so,ething else. sheets only go on if the sofa foled out and nothing on it yet. 
# remove just sets back to non, 

# setup shees class with material
    #put on sheets only if folded out and empty 
    #remocce sheets dets it back to none



########## WAVE 1 ##########
# Checking the behavior for creating an instance of SleeperSofa
assert issubclass(SleeperSofa, Couch), "SleeperSofa must be a subclass of Couch"
my_sofa = SleeperSofa(84, 40)
assert my_sofa.length == 84
assert my_sofa.width == 40
assert my_sofa.sheets is None
assert my_sofa.folded_out == False
assert my_sofa.area() == 3360
print("Wave 1 passed!")


########## WAVE 2 ##########
# Check behavior for folding sofa out
my_sofa.convert()
assert my_sofa.folded_out == True
assert my_sofa.length == 84
assert my_sofa.width == 80

# Check behavior for folding sofa back in
my_sofa.convert()
assert my_sofa.folded_out == False
assert my_sofa.length == 84
assert my_sofa.width == 40
print("Wave 2 passed!")

# if it folded in, fold it out and its double the width
# otherwise, fold it in, hald of the width


########## WAVE 3 ##########
# Check behavior for creating Sheets
silk_sheets = Sheets("silk")
assert silk_sheets.material == "silk"

# Check behavior for default Sheets material
cotton_sheets = Sheets()
assert cotton_sheets.material == "cotton"

# Test putting on sheets
my_sofa.convert()
my_sofa.put_on_sheets(silk_sheets)
assert my_sofa.sheets == silk_sheets

# Test that new sheets are NOT put on if there are other sheets already on the sofa
my_sofa.put_on_sheets(cotton_sheets)
assert my_sofa.sheets == silk_sheets

# Test removing sheets
my_sofa.remove_sheets()
assert my_sofa.sheets is None

# Test that sheets are NOT put on if the sofa is not folded out
my_sofa.convert()
my_sofa.put_on_sheets(silk_sheets)
assert my_sofa.sheets is None
print("Wave 3 passed!")


########## WAVE 4 ##########
# Fold out sofa and put on sheets to prepare for next test
my_sofa.convert()
my_sofa.put_on_sheets(cotton_sheets)

# Test that sofa does NOT convert if sheets are still on
my_sofa.convert()
assert my_sofa.folded_out == True
assert my_sofa.width == 80
assert my_sofa.sheets == cotton_sheets
print("Wave 4 passed!")

print("All tests passed!")
print("If time remains, discuss alternate design decisions you could have made, or other ways you may think to add more functionality to your code.")