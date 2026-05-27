import xml.etree.ElementTree as ET


def create_BkBp_Network(klarterxtganz,datenpunkt,networks,typ_flag):
    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "3")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")
    functionblock1 =ET.SubElement(row1,"functionblock")
    functionblock1.set("position","header")
    functionblock1.set("name",datenpunkt)
    functionblock1.set("type","BkBp")
    empty2 = ET.SubElement(row1, "empty")

    row2=ET.SubElement(network,"row")

    contact1=ET.SubElement(row2,"contact")
    contact1.set("type","open")
    contact1.set("name","DI_"+datenpunkt)

    functionblock2 =ET.SubElement(row2, "functionblock")
    functionblock2.set("position","top")
    functionblock2.set("type","BkBp")
	
    input1=ET.SubElement(functionblock2,"input")
    input1.set("name","Bp")
    
    output1=ET.SubElement(functionblock2,"output")
    output1.set("name","Wert")
    
    analog=ET.SubElement(row2,"analog")
    analog.set("type","output")
    analog.set("name",datenpunkt+"_Wert")

    row3 = ET.SubElement(network, "row")
	
    empty4 = ET.SubElement(row3, "empty")
    functionblock3 = ET.SubElement(row3, "functionblock")
    functionblock3.set("position", "bottom")
    functionblock3.set("type", "BkBp")
    
    output3 = ET.SubElement(functionblock3, "output")
    output3.set("name", "SyErr")
    empty5 = ET.SubElement(row3, "empty")

    #return ET.tostring(network, encoding='unicode')
	
	