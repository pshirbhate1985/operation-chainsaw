with open("opp.txt","w") as file:
    file.write(" My name is Shreeja, and I am 10 years old. I was born on July 18th, and every year I look forward to celebrating my birthday with lots of joy, cake, and gifts alongside my family and friends. I am a bright, energetic, and curious girl who loves exploring the world around me and learning something new every single day. Currently, I am in school where I enjoy listening to my teachers, working on fun projects, and discovering fascinating facts in my classes. My friends say I am cheerful and friendly, and I always try my best to be kind, honest, and helpful to everyone I meet. When I am not studying, I love spending my free time doing creative activities like drawing, reading exciting storybooks, and playing outdoor games. At home, I share a very special bond with my parents and family members, who always support me, guide me, and teach me good values. I enjoy helping out with small tasks around the house and spending quality time together on weekends. In the future, I want to keep working hard, stay confident, and achieve all my big dreams so that I can make my family proud and bring happiness to others.""So  always remember""Always believe in yourself, work hard, and follow your dreams.""Every day is a new chance to learn, grow, and shine.""Kindness is a gift everyone can afford to give.")
file.close()

with open("opp.txt","r") as file:
    data=file.readlines()
    print(" The words in this opperation file is .......................~ ")
    for line in data:
        word=line.split()
        print(word)
file.close()
