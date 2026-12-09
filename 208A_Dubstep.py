song = input()
old = " ".join([word for word in song.split("WUB") if word])
print(old)

# Function Implementation
song = input()
def oldsong(song):
  old = " ".join([word for word in song.split("WUB") if word])
  return old
print(oldsong(song))
