#The printrow(filled_positions:list, char): function creates a list of 5 spaces,
#then replaces spaces at positions in filled_positions with char.
#It joins the list into a string and returns it, 
#helping you build one row of an ASCII letter.
def printrow(filled_positions:list, char):
  row_out = [" "]*5
  for index in range(len(row_out)):
    if index in filled_positions:
      index
      row_out[index] = char
  concatenated_row_out = ''.join(row_out)
  return(concatenated_row_out)

#he printascii function loops through each row (0 to 6) and, for each letter,
# prints a row using printrow, followed by two spaces.
# This creates an ASCII art display of the initials side by side.
def printascii(initials:list, char_list:list):
  for col in range(7):
    for each, char in zip(range(len(initials)), char_list):
      print(printrow(initials[each][col], char) + "  ", end="")
    print("")
#You are creating the letter_M variable, which is a list of lists.
# Each inner list contains the positions where the letter “M” should appear in each row when printed as ASCII art.
# This helps draw the “M” shape!
letter_M = [
[0,4],
[0,1,3,4],
[0,1,3,4],
[0,2,4],
[0,4],
[0,4],
[0,4]
]
#You are looking at the definition of letter_K.
# Each inner list, like [0,4], shows which columns in a row should display the letter.
# This pattern helps draw the shape of the letter “K” in ASCII art.
letter_K = [
[0,4],
[0,3],
[0,2],
[0,1],
[0,2],
[0,3],
[0,4]
]

letter_A = [
  [2],
  [1, 3],
  [0, 4],
  list(range(5)),
  [0, 4],
  [0, 4],
  [0, 4],
] #You’re looking at the first row of the letter_A variable.
# The [2] means that, in the first row, only the third position (index 2) will display the chosen character,
# while the rest will be spaces

initials = [letter_M, letter_K, letter_A]
char_list = ["M", "K", "A"]
printascii(initials, char_list)
#You are creating a list called initials that holds the patterns for M, K, and A, and a list char_list with their corresponding letters.
# Then, you call printascii(letters, char_list) to print them in ASCII art form.
assert all(len(initial) == 7 for initial in initials), "All initials must have 7 rows"
#The line assert all(len(initial) == 7 for initial in initials),
# "All initials must have 7 rows" checks that every item in initials has exactly 7 rows.
# If not, it shows an error message.
# This helps ensure your initials are formatted correctly.
# don't check for multiples so len(initials) is wrong
