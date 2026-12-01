line = '2005, Athletics, Germany,Silver, 5'
first_comma_position = line.find(',')
second_command_position = line.find(',', first_comma_position + 1)
print (line [first_comma_position + 2:second_command_position])
