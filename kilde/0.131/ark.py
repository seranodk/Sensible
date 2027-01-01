from PIL import Image
w=Image.new('RGB',(6*300,5*400))
for j in range(5):
  for k in range(6): w.paste(Image.open(f'j{j}-{k}.png').convert('RGB').crop((93,350,693,1150)).resize((296,395)),(k*300,j*400))
w.save('jub.png')
