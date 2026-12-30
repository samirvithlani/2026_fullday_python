trainA=0
trainB=300

speedA=60
speedB=40

time=0

while trainA<trainB:
    
    trainA = trainA + speedA/60
    #trainb = 300 - 40/60 = .66
    #trainb = .66 - .66
    trainB = trainB-speedB/60
    #trainb = 300 - .66 299.33
    time+=1
    
    print(f"Train A pos =",trainA,"KM")
    print(f"Train B pos =",trainB,"KM")
    
    if trainA>=trainB:
        print("both train met..")
        #break