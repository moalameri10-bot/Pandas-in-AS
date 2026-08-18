import xml.etree.ElementTree as ET


def create_BkAp_OhDB_Network(klarterxtganz,datenpunkt,networks,
                        signal_art_typ,swmin_neu,swmax_neu,typ_flag):
    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "7")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")
    functionblock1 =ET.SubElement(row1,"functionblock")
    functionblock1.set("position","header")
    functionblock1.set("name","KL_"+datenpunkt)
    functionblock1.set("type","AInNorm")
    empty2 = ET.SubElement(row1, "empty")

    
    functionblock2 =ET.SubElement(row1,"functionblock")
    functionblock2.set("position","header")
    functionblock2.set("name",datenpunkt)
    functionblock2.set("type","BkAp")
    empty3 = ET.SubElement(row1, "empty")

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

    analog2=ET.SubElement(row3,"analog")
    analog2.set("type","input")
    analog2.set("name",signal_art)

    functionblock15 =ET.SubElement(row3,"functionblock")
    functionblock15.set("position","middle")
    functionblock15.set("type","AInNorm")
    
    input3=ET.SubElement(functionblock15,"input")
    input3.set("name","Typ")
    
    output3=ET.SubElement(functionblock15,"output")
    output3.set("name","Error")

    empty5 = ET.SubElement(row3, "empty")

    functionblock5 =ET.SubElement(row3,"functionblock")
    functionblock5.set("position","middle")
    functionblock5.set("type","BkAp")

    output4=ET.SubElement(functionblock5,"output")
    output4.set("name","WkUG")

    empty6 = ET.SubElement(row3, "empty")
    
    """if signal_art_typ == 0 or signal_art_typ == 3:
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
    empty9 = ET.SubElement(row3, "empty")"""

    row4=ET.SubElement(network,"row")
    
    match signal_art_typ:

        case 0:
            empty14 = ET.SubElement(row4, "empty")
        case 1:
            analog3 = ET.SubElement(row4, "analog")
            analog3.set("type","input")
            analog3.set("name","0") 
        case 2|3:
            analog3 = ET.SubElement(row4, "analog")
            analog3.set("type","input")
            analog3.set("name",swmin_neu)
        case _:
            analog3 = ET.SubElement(row4, "analog")
            analog3.set("type","input")
            analog3.set("name","BITTE BESCHALTEN")
    
    functionblock8 =ET.SubElement(row4, "functionblock")
    functionblock8.set("position","middle")
    functionblock8.set("type","AInNorm")
    
    input4=ET.SubElement(functionblock8,"input")
    input4.set("name","Min")
    
    empty7 = ET.SubElement(row4, "empty")

    functionblock9 =ET.SubElement(row4, "functionblock")
    functionblock9.set("position","middle")
    functionblock9.set("type","BkAp")
     
    output5=ET.SubElement(functionblock9,"output")
    output5.set("name","WgOG")
    empty8 = ET.SubElement(row4, "empty")

    row5=ET.SubElement(network,"row")

    match signal_art_typ:

        case 0:
            empty14 = ET.SubElement(row5, "empty")
        case 1:
            analog3 = ET.SubElement(row5, "analog")
            analog3.set("type","input")
            analog3.set("name","1000") 
        case 2|3:
            analog3 = ET.SubElement(row5, "analog")
            analog3.set("type","input")
            analog3.set("name",swmax_neu)
        case _:
            analog3 = ET.SubElement(row5, "analog")
            analog3.set("type","input")
            analog3.set("name","BITTE BESCHALTEN")

    functionblock11 =ET.SubElement(row5, "functionblock")
    functionblock11.set("position","middle")
    functionblock11.set("type","AInNorm")
    
    input5=ET.SubElement(functionblock11,"input")
    input5.set("name","Max")
    
    empty10 = ET.SubElement(row5, "empty")

    functionblock12 =ET.SubElement(row5, "functionblock")
    functionblock12.set("position","bottom")
    functionblock12.set("type","BkAp")
      
    output6=ET.SubElement(functionblock12,"output")
    output6.set("name","SyErr")
    empty11 = ET.SubElement(row5, "empty")

    row6=ET.SubElement(network,"row")

    empty12 = ET.SubElement(row6, "empty")
        
    functionblock14 =ET.SubElement(row6, "functionblock")
    functionblock14.set("position","middle")
    functionblock14.set("type","AInNorm")
    
    input6=ET.SubElement(functionblock14,"input")
    input6.set("name","OutErr")
    
    
    empty13 = ET.SubElement(row6, "empty")
    empty14 = ET.SubElement(row6, "empty")
    empty15 = ET.SubElement(row6, "empty")
    empty16 = ET.SubElement(row6, "empty")

    row7=ET.SubElement(network,"row")

    empty12 = ET.SubElement(row7, "empty")
        
    functionblock16 =ET.SubElement(row7, "functionblock")
    functionblock16.set("position","bottom")
    functionblock16.set("type","AInNorm")
    
    input7=ET.SubElement(functionblock16,"input")
    input7.set("name","TAbtast")
    
    
    empty13 = ET.SubElement(row7, "empty")
    empty14 = ET.SubElement(row7, "empty")
    empty15 = ET.SubElement(row7, "empty")
    empty16 = ET.SubElement(row7, "empty")
    
    #return ET.tostring(network, encoding='unicode')



















