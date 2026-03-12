import xml.etree.ElementTree as ET


def create_BkSb_Oertlich_Network(klarterxtganz,datenpunkt,networks,bm,rmv,
                                 sm_almk,typ_flag,constantermv):


    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "14")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")
    empty2 = ET.SubElement(row1, "empty")
    empty3 = ET.SubElement(row1, "empty")
    empty4 = ET.SubElement(row1, "empty")

    functionblock1 =ET.SubElement(row1,"functionblock")
    functionblock1.set("position","header")
    functionblock1.set("name",datenpunkt)
    functionblock1.set("type","BkSb")

    empty5 = ET.SubElement(row1, "empty")
    empty6 = ET.SubElement(row1, "empty")
    empty7 = ET.SubElement(row1, "empty")
    empty8 = ET.SubElement(row1, "empty")

    row2 = ET.SubElement(network, "row")
    
    contact1=ET.SubElement(row2, "contact")
    contact1.set("type", "open")
    contact1.set("name", "M_"+datenpunkt)

    line1 = ET.SubElement(row2, "line")
    line2 = ET.SubElement(row2, "line")
    line3 = ET.SubElement(row2, "line")

    functionblock2 =ET.SubElement(row2, "functionblock")
    functionblock2.set("position","top")
    functionblock2.set("type","BkSb")
    
    input1=ET.SubElement(functionblock2,"input")
    input1.set("name","FrgS1")
    
    output1=ET.SubElement(functionblock2,"output")
    output1.set("name","S1")

    line4 = ET.SubElement(row2, "line")
    line5 = ET.SubElement(row2, "line")
    line6 = ET.SubElement(row2, "line")

    coil1=ET.SubElement(row2,"coil")
    coil1.set("type","open")
    coil1.set("name","DO_"+datenpunkt)

    row3 = ET.SubElement(network, "row")

    empty9 = ET.SubElement(row3, "empty")
    empty10 = ET.SubElement(row3, "empty")
    empty11 = ET.SubElement(row3, "empty")
    empty12 = ET.SubElement(row3, "empty")

    functionblock3 =ET.SubElement(row3, "functionblock")
    functionblock3.set("position","middle")
    functionblock3.set("type","BkSb")
    
    input2=ET.SubElement(functionblock3,"input")
    input2.set("name","FrgS2")
    
    output2=ET.SubElement(functionblock3,"output")
    output2.set("name","S2")

    empty13 = ET.SubElement(row3, "empty")
    empty14 = ET.SubElement(row3, "empty")
    empty15 = ET.SubElement(row3, "empty")
    empty16 = ET.SubElement(row3, "empty")

    row4 = ET.SubElement(network, "row")

    empty17 = ET.SubElement(row4, "empty")
    empty18 = ET.SubElement(row4, "empty")
    empty19 = ET.SubElement(row4, "empty")
    empty20 = ET.SubElement(row4, "empty")

    functionblock4 =ET.SubElement(row4, "functionblock")
    functionblock4.set("position","middle")
    functionblock4.set("type","BkSb")
    
    input3=ET.SubElement(functionblock4,"input")
    input3.set("name","FrgS3")
    
    output3=ET.SubElement(functionblock4,"output")
    output3.set("name","S3")

    empty21 = ET.SubElement(row4, "empty")
    empty22 = ET.SubElement(row4, "empty")
    empty23 = ET.SubElement(row4, "empty")
    empty24 = ET.SubElement(row4, "empty")

    row5 = ET.SubElement(network, "row")

    empty25 = ET.SubElement(row5, "empty")
    empty26 = ET.SubElement(row5, "empty")
    empty27 = ET.SubElement(row5, "empty")
    empty28 = ET.SubElement(row5, "empty")

    functionblock5 =ET.SubElement(row5, "functionblock")
    functionblock5.set("position","middle")
    functionblock5.set("type","BkSb")

    empty29 = ET.SubElement(row5, "empty")

    if rmv == 1:
        rmv_wert= datenpunkt[:7] + "SBxR" + datenpunkt[11:]
    else:
        rmv_wert= "FEHLT"

    functionblock6 =ET.SubElement(row5, "functionblock")
    functionblock6.set("position","header")
    functionblock6.set("name",rmv_wert)
    functionblock6.set("type","BkAl")

    empty30 = ET.SubElement(row5, "empty")

    row6 = ET.SubElement(network, "row")
    
    if bm == 1:
        bm_wert = datenpunkt[:7] + "BMxx" + datenpunkt[11:] + "_Wert"
    else:
        bm_wert = "FEHLT"

    contact2=ET.SubElement(row6, "contact")
    contact2.set("type", "open")
    contact2.set("name",bm_wert )

    line7 = ET.SubElement(row6, "line")
    line8 = ET.SubElement(row6, "line")
    line9 = ET.SubElement(row6, "line")

    functionblock7 =ET.SubElement(row6, "functionblock")
    functionblock7.set("position","middle")
    functionblock7.set("type","BkSb")
    
    input4=ET.SubElement(functionblock7,"input")
    input4.set("name","RmgS1")
    
    output4=ET.SubElement(functionblock7,"output")
    output4.set("name","RmvSx")

    contact3=ET.SubElement(row6, "contact")
    contact3.set("type", "closed")
    contact3.set("name", datenpunkt[:7] + "OExx" + datenpunkt[11:] + "_Wert")

    functionblock8 =ET.SubElement(row6, "functionblock")
    functionblock8.set("position","top")
    functionblock8.set("type","BkAl")

    input5=ET.SubElement(functionblock8,"input")
    input5.set("name","Al")
    
    output5=ET.SubElement(functionblock8,"output")
    output5.set("name","Ausl")

    empty31 = ET.SubElement(row6, "empty")

    row7 = ET.SubElement(network, "row")

    empty32 = ET.SubElement(row7, "empty")
    empty33 = ET.SubElement(row7, "empty")
    empty34 = ET.SubElement(row7, "empty")
    empty35 = ET.SubElement(row7, "empty")

    functionblock9 =ET.SubElement(row7, "functionblock")
    functionblock9.set("position","middle")
    functionblock9.set("type","BkSb")

    input6=ET.SubElement(functionblock9,"input")
    input6.set("name","RmgS2")
    
    output6=ET.SubElement(functionblock9,"output")
    output6.set("name","RmvSb")

    empty36 = ET.SubElement(row7, "empty")

    functionblock10 =ET.SubElement(row7, "functionblock")
    functionblock10.set("position","middle")
    functionblock10.set("type","BkAl")

    output7=ET.SubElement(functionblock10,"output")
    output7.set("name","AlMk")

    empty37 = ET.SubElement(row7, "empty")

    row8 = ET.SubElement(network, "row")

    empty38 = ET.SubElement(row8, "empty")
    empty39 = ET.SubElement(row8, "empty")
    empty40 = ET.SubElement(row8, "empty")
    empty41 = ET.SubElement(row8, "empty")

    functionblock11 =ET.SubElement(row8, "functionblock")
    functionblock11.set("position","middle")
    functionblock11.set("type","BkSb")

    input7=ET.SubElement(functionblock11,"input")
    input7.set("name","RmgS3")
    
    output8=ET.SubElement(functionblock11,"output")
    output8.set("name","SyErr")

    empty42 = ET.SubElement(row8, "empty")

    functionblock12 =ET.SubElement(row8, "functionblock")
    functionblock12.set("position","middle")
    functionblock12.set("type","BkAl")

    output9=ET.SubElement(functionblock12,"output")
    output9.set("name","SyErr")

    empty43 = ET.SubElement(row8, "empty")

    row9 = ET.SubElement(network, "row")

    contact4=ET.SubElement(row9, "contact")
    contact4.set("type", "open")
    contact4.set("name",datenpunkt[:7] + "OExx" + datenpunkt[11:] + "_Wert")

    function1 =ET.SubElement(row9, "function")
    function1.set("position","top")
    function1.set("type","SEL")

    input8=ET.SubElement(function1,"input")
    input8.set("name","G")
    
    output10=ET.SubElement(function1,"output")
    output10.set("name","40")

    line10 = ET.SubElement(row9, "line")

    functionblock13 =ET.SubElement(row9, "functionblock")
    functionblock13.set("position","middle")
    functionblock13.set("type","BkSb")

    input9=ET.SubElement(functionblock13,"input")
    input9.set("name","LfzSx")

    empty44 = ET.SubElement(row9, "empty")

    functionblock14 =ET.SubElement(row9, "functionblock")
    functionblock14.set("position","middle")
    functionblock14.set("type","BkAl")

    empty45 = ET.SubElement(row9, "empty")

    row10 = ET.SubElement(network, "row")

    analog1 =ET.SubElement(row10,"analog")
    analog1.set("type","input")
    analog1.set("name",constantermv)

    functionblock15 =ET.SubElement(row10, "functionblock")
    functionblock15.set("position","middle")
    functionblock15.set("type","SEL")

    input10=ET.SubElement(functionblock15,"input")
    input10.set("name","IN0")

    empty46 = ET.SubElement(row10, "empty")

    functionblock16 =ET.SubElement(row10, "functionblock")
    functionblock16.set("position","middle")
    functionblock16.set("type","BkSb")

    input11=ET.SubElement(functionblock16,"input")
    input11.set("name","RmgSb")

    empty47 = ET.SubElement(row10, "empty")

    functionblock17 =ET.SubElement(row10, "functionblock")
    functionblock17.set("position","middle")
    functionblock17.set("type","BkAl")

    empty48 = ET.SubElement(row10, "empty")

    row11 = ET.SubElement(network, "row")

    analog2 =ET.SubElement(row11,"analog")
    analog2.set("type","input")
    analog2.set("name","0")

    functionblock18 =ET.SubElement(row11, "functionblock")
    functionblock18.set("position","bottom")
    functionblock18.set("type","SEL")

    input12=ET.SubElement(functionblock18,"input")
    input12.set("name","IN1")

    empty49 = ET.SubElement(row11, "empty")

    functionblock19 =ET.SubElement(row11, "functionblock")
    functionblock19.set("position","middle")
    functionblock19.set("type","BkSb")

    input13=ET.SubElement(functionblock19,"input")
    input13.set("name","LfzSb")

    empty50 = ET.SubElement(row11, "empty")

    functionblock20 =ET.SubElement(row11, "functionblock")
    functionblock20.set("position","middle")
    functionblock20.set("type","BkAl")

    empty51 = ET.SubElement(row11, "empty")

    row12 = ET.SubElement(network, "row")

    if sm_almk == 1:
        sm_almk_wert= datenpunkt[:7] + "SMxx" + datenpunkt[11:] + "_AlMk"
    
        contact5=ET.SubElement(row12, "contact")
        contact5.set("type", "open")
        contact5.set("name", sm_almk_wert)

        line11 = ET.SubElement(row12, "line")
        line12 = ET.SubElement(row12, "line")
        line13 = ET.SubElement(row12, "line")
    else:
        empty63= ET.SubElement(row12, "empty")
        empty64= ET.SubElement(row12, "empty")
        empty65= ET.SubElement(row12, "empty")
        empty66= ET.SubElement(row12, "empty")

    functionblock21 =ET.SubElement(row12, "functionblock")
    functionblock21.set("position","bottom")
    functionblock21.set("type","BkSb")

    input14=ET.SubElement(functionblock21,"input")
    input14.set("name","Stoe")

    empty52 = ET.SubElement(row12, "empty")

    functionblock22 =ET.SubElement(row12, "functionblock")
    functionblock22.set("position","middle")
    functionblock22.set("type","BkAl")

    empty53 = ET.SubElement(row12, "empty")

    row13 = ET.SubElement(network, "row")

    contact6=ET.SubElement(row13, "contact")
    contact6.set("type", "open")
    contact6.set("name","QUITTIERUNG")

    line14 = ET.SubElement(row13, "line")
    line15 = ET.SubElement(row13, "line")
    line16 = ET.SubElement(row13, "line")
    line17 = ET.SubElement(row13, "line")
    line18 = ET.SubElement(row13, "line")
    line19 = ET.SubElement(row13, "line")

    functionblock23 =ET.SubElement(row13, "functionblock")
    functionblock23.set("position","middle")
    functionblock23.set("type","BkAl")

    input15=ET.SubElement(functionblock23,"input")
    input15.set("name","Quit")

    empty54 = ET.SubElement(row13, "empty")

    row14 = ET.SubElement(network, "row")

    empty55 = ET.SubElement(row14, "empty")
    empty56 = ET.SubElement(row14, "empty")
    empty57 = ET.SubElement(row14, "empty")
    empty58 = ET.SubElement(row14, "empty")
    empty59 = ET.SubElement(row14, "empty")
    empty60 = ET.SubElement(row14, "empty")
    empty61 = ET.SubElement(row14, "empty")

    functionblock24 =ET.SubElement(row14, "functionblock")
    functionblock24.set("position","bottom")
    functionblock24.set("type","BkAl")

    empty62 = ET.SubElement(row14, "empty")

    #return ET.tostring(network, encoding='unicode')
















    




    

	

    
