import xml.etree.ElementTree as ET


def create_BkAp_Network(klarterxtganz,datenpunkt,networks,
                        signal_art_typ,swmin_neu,swmax_neu,typ_flag):
    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "10")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")
    functionblock1 =ET.SubElement(row1,"functionblock")
    functionblock1.set("position","header")
    functionblock1.set("name","KL_"+datenpunkt)
    functionblock1.set("type","AInNorm")
    empty2 = ET.SubElement(row1, "empty")
    empty3 = ET.SubElement(row1, "empty")
    empty4 = ET.SubElement(row1, "empty")
    
    functionblock2 =ET.SubElement(row1,"functionblock")
    functionblock2.set("position","header")
    functionblock2.set("name",datenpunkt)
    functionblock2.set("type","BkAp")
    empty5 = ET.SubElement(row1, "empty")

    row2 = ET.SubElement(network, "row")

    analog1=ET.SubElement(row2,"analog")
    analog1.set("type","input")
    analog1.set("name","AI_"+datenpunkt)
	
    functionblock3 =ET.SubElement(row2, "functionblock")
    functionblock3.set("position","top")
    functionblock3.set("type","AInNorm")
    
    input1=ET.SubElement(functionblock3,"input")
    input1.set("name","In")
    
    output1=ET.SubElement(functionblock3,"output")
    output1.set("name","Out")
    line1 = ET.SubElement(row2, "line")
    line2 = ET.SubElement(row2, "line")
    line3 = ET.SubElement(row2, "line")

    
    functionblock4 =ET.SubElement(row2, "functionblock")
    functionblock4.set("position","top")
    functionblock4.set("type","BkAp")

    input2=ET.SubElement(functionblock4,"input")
    input2.set("name","Ap")
    
    output2=ET.SubElement(functionblock4,"output")
    output2.set("name","Wert")

    analog1=ET.SubElement(row2,"analog")
    analog1.set("type","output")
    analog1.set("name",datenpunkt+"_Wert")
    

    row3 = ET.SubElement(network, "row")

    empty7 = ET.SubElement(row3, "empty")
    functionblock5 =ET.SubElement(row3,"functionblock")
    functionblock5.set("position","middle")
    functionblock5.set("type","AInNorm")

    if signal_art_typ == 0 or signal_art_typ == 3:
        db=datenpunkt[:9] + "DB" + datenpunkt[11:]
    else: db = "BITTE BESCHALTEN"

    functionblock6 =ET.SubElement(row3,"functionblock")
    functionblock6.set("position","header")
    functionblock6.set("name",db)
    functionblock6.set("type","BkAl")

    

    empty8 = ET.SubElement(row3, "empty")
    functionblock7 =ET.SubElement(row3,"functionblock")
    functionblock7.set("position","middle")
    functionblock7.set("type","BkAp")
    empty9 = ET.SubElement(row3, "empty")

    row4=ET.SubElement(network,"row")
    
    match signal_art_typ: 
        case 0:
            signal_art = "CONST_AI_Typ_0"
        case 1:
            signal_art = "CONST_AI_Typ_1"
        case 2:
            signal_art = "CONST_AI_Typ_2"
        case 3:
            signal_art = "CONST_AI_Typ_3"
        case _:
            signal_art = "BITTE BESCHALTEN"
        

    analog2=ET.SubElement(row4,"analog")
    analog2.set("type","input")
    analog2.set("name",signal_art)
    
    functionblock8 =ET.SubElement(row4, "functionblock")
    functionblock8.set("position","middle")
    functionblock8.set("type","AInNorm")
    
    input3=ET.SubElement(functionblock8,"input")
    input3.set("name","Typ")
    
    output3=ET.SubElement(functionblock8,"output")
    output3.set("name","Error")
    

    functionblock9 =ET.SubElement(row4, "functionblock")
    functionblock9.set("position","top")
    functionblock9.set("type","BkAl")
    
    input4=ET.SubElement(functionblock9,"input")
    input4.set("name","Al")
    
    output4=ET.SubElement(functionblock9,"output")
    output4.set("name","Ausl")
    empty12 = ET.SubElement(row4, "empty")

    functionblock10 =ET.SubElement(row4, "functionblock")
    functionblock10.set("position","middle")
    functionblock10.set("type","BkAp")

    output5=ET.SubElement(functionblock10,"output")
    output5.set("name","WkUG")
    empty13 = ET.SubElement(row4, "empty")

    row5=ET.SubElement(network,"row")

    match signal_art_typ:

        case 0:
            empty14 = ET.SubElement(row5, "empty")
        case 1:
            analog3 = ET.SubElement(row5, "analog")
            analog3.set("type","input")
            analog3.set("name","0") 
        case 2|3:
            analog3 = ET.SubElement(row5, "analog")
            analog3.set("type","input")
            analog3.set("name",swmin_neu)
        case _:
            analog3 = ET.SubElement(row5, "analog")
            analog3.set("type","input")
            analog3.set("name","BITTE BESCHALTEN")

    functionblock11 =ET.SubElement(row5, "functionblock")
    functionblock11.set("position","middle")
    functionblock11.set("type","AInNorm")
    
    input5=ET.SubElement(functionblock11,"input")
    input5.set("name","Min")
    
    functionblock12 =ET.SubElement(row5, "functionblock")
    functionblock12.set("position","middle")
    functionblock12.set("type","BkAl")
      
    output6=ET.SubElement(functionblock12,"output")
    output6.set("name","AlMk")
    #empty15 = ET.SubElement(row5, "empty")

    analog=ET.SubElement(row5,"analog")
    analog.set("type","output")
    analog.set("name",datenpunkt[:9]+"DB"+datenpunkt[11:]+"_AlMk")

    functionblock13 =ET.SubElement(row5, "functionblock")
    functionblock13.set("position","middle")
    functionblock13.set("type","BkAp")

    output7=ET.SubElement(functionblock13,"output")
    output7.set("name","WgOG")
    empty16 = ET.SubElement(row5, "empty")

    row6=ET.SubElement(network,"row")

    match signal_art_typ:

        case 0:
            empty17 = ET.SubElement(row6, "empty")
        case 1:
            analog4 = ET.SubElement(row6, "analog")
            analog4.set("type","input")
            analog4.set("name","1000") 
        case 2|3:
            analog4 = ET.SubElement(row6, "analog")
            analog4.set("type","input")
            analog4.set("name",swmax_neu)
        case _:
            analog4 = ET.SubElement(row6, "analog")
            analog4.set("type","input")
            analog4.set("name","BITTE BESCHALTEN")

    functionblock14 =ET.SubElement(row6, "functionblock")
    functionblock14.set("position","middle")
    functionblock14.set("type","AInNorm")
    
    input6=ET.SubElement(functionblock14,"input")
    input6.set("name","Max")
    
    functionblock15 =ET.SubElement(row6, "functionblock")
    functionblock15.set("position","middle")
    functionblock15.set("type","BkAl")
      
    output8=ET.SubElement(functionblock15,"output")
    output8.set("name","SyErr")
    empty18 = ET.SubElement(row6, "empty")

    functionblock16 =ET.SubElement(row6, "functionblock")
    functionblock16.set("position","bottom")
    functionblock16.set("type","BkAp")

    output9=ET.SubElement(functionblock16,"output")
    output9.set("name","SyErr")
    empty19 = ET.SubElement(row6, "empty")

    row7=ET.SubElement(network,"row")

    empty20 = ET.SubElement(row7, "empty")
        
    functionblock17 =ET.SubElement(row7, "functionblock")
    functionblock17.set("position","middle")
    functionblock17.set("type","AInNorm")
    
    input7=ET.SubElement(functionblock17,"input")
    input7.set("name","OutErr")
    
    functionblock18 =ET.SubElement(row7, "functionblock")
    functionblock18.set("position","middle")
    functionblock18.set("type","BkAl")
    empty21 = ET.SubElement(row7, "empty")
    empty22 = ET.SubElement(row7, "empty")
    empty23 = ET.SubElement(row7, "empty")
    empty24 = ET.SubElement(row7, "empty")

    row8=ET.SubElement(network,"row")

    empty21 = ET.SubElement(row8, "empty")
        
    functionblock19 =ET.SubElement(row8, "functionblock")
    functionblock19.set("position","bottom")
    functionblock19.set("type","AInNorm")
    
    input8=ET.SubElement(functionblock19,"input")
    input8.set("name","TAbtast")
    
    functionblock20 =ET.SubElement(row8, "functionblock")
    functionblock20.set("position","middle")
    functionblock20.set("type","BkAl")
    empty21 = ET.SubElement(row8, "empty")
    empty22 = ET.SubElement(row8, "empty")
    empty23 = ET.SubElement(row8, "empty")
    empty24 = ET.SubElement(row8, "empty")

    row9=ET.SubElement(network,"row")

    contact1=ET.SubElement(row9, "contact")
    contact1.set("type", "open")
    contact1.set("name", "QUITTIERUNG")

    line4 = ET.SubElement(row9, "line")
    line5 = ET.SubElement(row9, "line")
    
    functionblock21 =ET.SubElement(row9, "functionblock")
    functionblock21.set("position","middle")
    functionblock21.set("type","BkAl")
    
    input9=ET.SubElement(functionblock21,"input")
    input9.set("name","Quit")
    
    empty25 = ET.SubElement(row9, "empty")
    empty26 = ET.SubElement(row9, "empty")
    empty27 = ET.SubElement(row9, "empty")
    empty28 = ET.SubElement(row9, "empty")

    row10=ET.SubElement(network,"row")
    
    empty29 = ET.SubElement(row10, "empty")
    empty30 = ET.SubElement(row10, "empty")
    empty31 = ET.SubElement(row10, "empty")
    functionblock22 =ET.SubElement(row10, "functionblock")
    functionblock22.set("position","bottom")
    functionblock22.set("type","BkAl")
    empty32 = ET.SubElement(row10, "empty")
    empty33 = ET.SubElement(row10, "empty")
    empty34 = ET.SubElement(row10, "empty")
    empty35 = ET.SubElement(row10, "empty")

    #return ET.tostring(network, encoding='unicode')



















