import xml.etree.ElementTree as ET


def create_BkSbOhRMV_Network(klarterxtganz,datenpunkt,networks,typ_flag,sm_almk):


    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "11")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")

    functionblock1 =ET.SubElement(row1,"functionblock")
    functionblock1.set("position","header")
    functionblock1.set("name",datenpunkt)
    functionblock1.set("type","BkSb")

    empty2 = ET.SubElement(row1, "empty")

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

    row5 =ET.SubElement(network, "row")

    contact2= ET.SubElement(row5,"contact")
    contact2.set("type", "open")
    contact2.set("name", datenpunkt+".S1")
    
    functionblock5 =ET.SubElement(row5,"functionblock")
    functionblock5.set("position","middle")
    functionblock5.set("type","BkSb")

    input4=ET.SubElement(functionblock5,"input")
    input4.set("name","RmgS1")

    output4=ET.SubElement(functionblock5,"output")
    output4.set("name","RmvSx")

    empty8 = ET.SubElement(row5, "empty")

    row6 =ET.SubElement(network, "row")

    empty9 = ET.SubElement(row6, "empty")
    
    functionblock6 =ET.SubElement(row6,"functionblock")
    functionblock6.set("position","middle")
    functionblock6.set("type","BkSb")

    input5=ET.SubElement(functionblock6,"input")
    input5.set("name","RmgS2")

    output5=ET.SubElement(functionblock6,"output")
    output5.set("name","RmvSb")

    empty10 = ET.SubElement(row6, "empty")

    row7 =ET.SubElement(network, "row")

    empty11 = ET.SubElement(row7, "empty")
    
    functionblock7 =ET.SubElement(row7,"functionblock")
    functionblock7.set("position","middle")
    functionblock7.set("type","BkSb")

    input6=ET.SubElement(functionblock7,"input")
    input6.set("name","RmgS3")

    output6=ET.SubElement(functionblock7,"output")
    output6.set("name","SyErr")

    empty12 = ET.SubElement(row7, "empty")

    row8 =ET.SubElement(network, "row")

    analog1 = ET.SubElement(row8, "analog")
    analog1.set("type","input")
    analog1.set("name","0")
    
    functionblock8 =ET.SubElement(row8,"functionblock")
    functionblock8.set("position","middle")
    functionblock8.set("type","BkSb")

    input7=ET.SubElement(functionblock8,"input")
    input7.set("name","LfzSx")

    empty13 = ET.SubElement(row8, "empty")

    row9 =ET.SubElement(network, "row")

    empty14 = ET.SubElement(row9, "empty")

    functionblock9 =ET.SubElement(row9,"functionblock")
    functionblock9.set("position","middle")
    functionblock9.set("type","BkSb")

    input8=ET.SubElement(functionblock9,"input")
    input8.set("name","RmgSb")

    empty15 = ET.SubElement(row9, "empty")

    row10 =ET.SubElement(network, "row")

    empty16 = ET.SubElement(row10, "empty")

    functionblock10 =ET.SubElement(row10,"functionblock")
    functionblock10.set("position","middle")
    functionblock10.set("type","BkSb")

    input9=ET.SubElement(functionblock10,"input")
    input9.set("name","LfzSb")

    empty17 = ET.SubElement(row10, "empty")

    row11 =ET.SubElement(network, "row")
    
    if sm_almk == 1:
        sm_almk_wert= datenpunkt[:7] + "SMxx" + datenpunkt[11:] + "_AlMk"
    
        contact5=ET.SubElement(row11, "contact")
        contact5.set("type", "open")
        contact5.set("name", sm_almk_wert)
    else:
        empty63= ET.SubElement(row11, "empty")
    

    functionblock10 =ET.SubElement(row11,"functionblock")
    functionblock10.set("position","bottom")
    functionblock10.set("type","BkSb")

    input9=ET.SubElement(functionblock10,"input")
    input9.set("name","Stoe")

    empty19 = ET.SubElement(row11, "empty")
    #return ET.tostring(network, encoding='unicode')