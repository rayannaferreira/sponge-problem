def sponge_case(sentence):
    new_string = ""
    flag = 0
    lower_sentence = sentence.lower()
    upper_sentence = sentence.upper()

    for i in range(len(sentence)):
        if sentence[i] == " ":
            flag = 1
        if flag % 2 == 0:
            new_string += lower_sentence[i]
        else:
            new_string += upper_sentence[i]
        flag += 1

        print(new_string)

    return new_string


# Test cases
assert sponge_case("spongebob") == "sPoNgEbOb"
assert sponge_case("Who are YOU calling A Pinhead") == "wHo aRe yOu cAlLiNg a pInHeAd"
assert sponge_case("WHAT is UP my dude") == "wHaT iS uP mY dUdE"
assert sponge_case("E") == "e"
assert sponge_case("e") == "e"

print("All tests passed!")
print("Discuss time and space complexity if there's time remaining")
