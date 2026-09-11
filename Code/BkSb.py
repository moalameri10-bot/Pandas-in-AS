import xml.etree.ElementTree as ET


def create_BkSb_Network(klarterxtganz,datenpunkt,networks,typ_flag,sm_almk):


    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "14")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")

    functionblock1 =ET.SubElement(row1,"functionblock")
    functionblock1.set("position","header")
    functionblock1.set("name",datenpunkt)
    functionblock1.set("type","BkSb")

    empty2 = ET.SubElement(row1, "empty")
    empty21 = ET.SubElement(row1, "empty")
    empty22 = ET.SubElement(row1, "empty")
    empty23 = ET.SubElement(row1, "empty")

    row2=ET.SubElement(network, "row")

    contact1= ET.SubElement(row2,"contact")
    contact1.set("type", "open")
    contact1.set("name", "M_"+datenpunkt)

    functionblock2 =ET.SubElement(row2,"functionblock")
    functionblock2.set("position","top")
    functionblock2.set("type","BkSb")

    input1=ET.SubElement(functionblock2,"input")
    input1.set("name","FrgS1")

    output1=ET.SubElement(functionblock2,"output")
    output1.set("name","S1")

    line1 = ET.SubElement(row2, "line")
    line2 = ET.SubElement(row2, "line")
    line3 = ET.SubElement(row2, "line")

    coil1= ET.SubElement(row2,"coil")
    coil1.set("type","open")
    coil1.set("name","DO_"+ datenpunkt)

    row3 =ET.SubElement(network, "row")

    empty3 = ET.SubElement(row3, "empty")
    
    functionblock3 =ET.SubElement(row3,"functionblock")
    functionblock3.set("position","middle")
    functionblock3.set("type","BkSb")

    input2=ET.SubElement(functionblock3,"input")
    input2.set("name","FrgS2")

    output2=ET.SubElement(functionblock3,"output")
    output2.set("name","S2")

    empty4 = ET.SubElement(row3, "empty")
    empty41 = ET.SubElement(row3, "empty")
    empty42 = ET.SubElement(row3, "empty")
    empty43 = ET.SubElement(row3, "empty")

    row4 =ET.SubElement(network, "row")

    empty5 = ET.SubElement(row4, "empty")
    
    functionblock4 =ET.SubElement(row4,"functionblock")
    functionblock4.set("position","middle")
    functionblock4.set("type","BkSb")

    input3=ET.SubElement(functionblock4,"input")
    input3.set("name","FrgS3")

    output3=ET.SubElement(functionblock4,"output")
    output3.set("name","S3")

    empty6 = ET.SubElement(row4, "empty")
    empty62 = ET.SubElement(row4, "empty")
    empty63 = ET.SubElement(row4, "empty")
    empty64 = ET.SubElement(row4, "empty") 

    row5 =ET.SubElement(network, "row")

    empty65 = ET.SubElement(row5, "empty")

       
    functionblock5 =ET.SubElement(row5,"functionblock")
    functionblock5.set("position","middle")
    functionblock5.set("type","BkSb")

    empty66 = ET.SubElement(row5, "empty")

    
    functionblock51 =ET.SubElement(row5,"functionblock")
    functionblock51.set("position","header")
    functionblock51.set("name",datenpunkt[:10]+"R"+datenpunkt[11:])
    functionblock51.set("type","BkAl")

    empty67 = ET.SubElement(row5, "empty")


    

    
    row6 =ET.SubElement(network, "row")

    contact2= ET.SubElement(row6,"contact")
    contact2.set("type", "open")
    contact2.set("name", datenpunkt[:7] + "BMxx" + datenpunkt[11:] + "_Wert")
    
    functionblock6 =ET.SubElement(row6,"functionblock")
    functionblock6.set("position","middle")
    functionblock6.set("type","BkSb")


    input4=ET.SubElement(functionblock6,"input")
    input4.set("name","RmgS1")

    output4=ET.SubElement(functionblock6,"output")
    output4.set("name","RmvSx")
    
    line4 = ET.SubElement(row6,"line")

    functionblock61 =ET.SubElement(row6,"functionblock")
    functionblock61.set("position","top")
    functionblock61.set("type","BkAl")

    input41=ET.SubElement(functionblock61,"input")
    input41.set("name","Al")

    output41=ET.SubElement(functionblock61,"output")
    output41.set("name","Ausl")


    empty10 = ET.SubElement(row6, "empty")

    row7 =ET.SubElement(network, "row")

    empty70 = ET.SubElement(row7, "empty")

    functionblock71 =ET.SubElement(row7,"functionblock")
    functionblock71.set("position","middle")
    functionblock71.set("type","BkSb")


    input71=ET.SubElement(functionblock71,"input")
    input71.set("name","RmgS2")

    output47=ET.SubElement(functionblock71,"output")
    output47.set("name","RmvSb")
    
    empty71 = ET.SubElement(row7, "empty")

    functionblock72 =ET.SubElement(row7,"functionblock")
    functionblock72.set("position","middle")
    functionblock72.set("type","BkAl")

    output72=ET.SubElement(functionblock72,"output")
    output72.set("name","AlMk")

    coil2= ET.SubElement(row7,"coil")
    coil2.set("type","open")
    coil2.set("name",datenpunkt[:10]+"R"+datenpunkt[11:]+"_AlMk")
      

    row8 =ET.SubElement(network, "row")

    empty82 = ET.SubElement(row8, "empty")

    functionblock81 =ET.SubElement(row8,"functionblock")
    functionblock81.set("position","middle")
    functionblock81.set("type","BkSb")

    input6=ET.SubElement(functionblock81,"input")
    input6.set("name","RmgS3")

    output6=ET.SubElement(functionblock81,"output")
    output6.set("name","SyErr")

    empty83 = ET.SubElement(row8, "empty")


    functionblock82 =ET.SubElement(row8,"functionblock")
    functionblock82.set("position","middle")
    functionblock82.set("type","BkAl")


    output66=ET.SubElement(functionblock82,"output")
    output66.set("name","SyErr")

    empty84 = ET.SubElement(row8, "empty")


    row9 =ET.SubElement(network, "row")

    analog1 = ET.SubElement(row9, "analog")
    analog1.set("type","input")
    analog1.set("name","0")
    
    functionblock8 =ET.SubElement(row9,"functionblock")
    functionblock8.set("position","middle")
    functionblock8.set("type","BkSb")

    input7=ET.SubElement(functionblock8,"input")
    input7.set("name","LfzSx")

    empty13 = ET.SubElement(row9, "empty")

    functionblock98 =ET.SubElement(row9,"functionblock")
    functionblock98.set("position","middle")
    functionblock98.set("type","BkAl")

    empty93 = ET.SubElement(row9, "empty")

    row10 =ET.SubElement(network, "row")

    empty14 = ET.SubElement(row10, "empty")

    functionblock9 =ET.SubElement(row10,"functionblock")
    functionblock9.set("position","middle")
    functionblock9.set("type","BkSb")

    input8=ET.SubElement(functionblock9,"input")
    input8.set("name","RmgSb")

    empty15 = ET.SubElement(row10, "empty")

    functionblock108 =ET.SubElement(row10,"functionblock")
    functionblock108.set("position","middle")
    functionblock108.set("type","BkAl")

    empty105 = ET.SubElement(row10, "empty")

    row11 =ET.SubElement(network, "row")

    empty16 = ET.SubElement(row11, "empty")

    functionblock10 =ET.SubElement(row11,"functionblock")
    functionblock10.set("position","middle")
    functionblock10.set("type","BkSb")

    input9=ET.SubElement(functionblock10,"input")
    input9.set("name","LfzSb")

    empty17 = ET.SubElement(row11, "empty")

    functionblock118 =ET.SubElement(row11,"functionblock")
    functionblock118.set("position","middle")
    functionblock118.set("type","BkAl")

    empty117 = ET.SubElement(row11, "empty")

    row12 =ET.SubElement(network, "row")

    if sm_almk == 1:
        sm_almk_wert= datenpunkt[:7] + "SMxx" + datenpunkt[11:] + "_AlMk"
    
        contact5=ET.SubElement(row12, "contact")
        contact5.set("type", "open")
        contact5.set("name", sm_almk_wert)

    else:
        empty63= ET.SubElement(row12, "empty")
        
    functionblock110 =ET.SubElement(row12,"functionblock")
    functionblock110.set("position","bottom")
    functionblock110.set("type","BkSb")

    input99=ET.SubElement(functionblock110,"input")
    input99.set("name","Stoe")

    empty128 = ET.SubElement(row12, "empty")

    functionblock128 =ET.SubElement(row12,"functionblock")
    functionblock128.set("position","middle")
    functionblock128.set("type","BkAl")

    empty19 = ET.SubElement(row12, "empty")

    row13 =ET.SubElement(network, "row")

    contact13= ET.SubElement(row13,"contact")
    contact13.set("type", "open")
    contact13.set("name", "QUITTIERUNG")

    line11 = ET.SubElement(row13, "line")
    line21 = ET.SubElement(row13, "line")
    line31 = ET.SubElement(row13, "line")

    functionblock129 =ET.SubElement(row13,"functionblock")
    functionblock129.set("position","middle")
    functionblock129.set("type","BkAl")

    input9=ET.SubElement(functionblock129,"input")
    input9.set("name","Quit")

    empty139 = ET.SubElement(row13, "empty")

    row14 =ET.SubElement(network, "row")
    empty141 = ET.SubElement(row14, "empty")
    empty142 = ET.SubElement(row14, "empty")
    empty143 = ET.SubElement(row14, "empty")
    empty144 = ET.SubElement(row14, "empty")

    functionblock129 =ET.SubElement(row14,"functionblock")
    functionblock129.set("position","bottom")
    functionblock129.set("type","BkAl")


    empty145 = ET.SubElement(row14, "empty")

    #return ET.tostring(network, encoding='unicode')