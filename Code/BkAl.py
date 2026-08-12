import xml.etree.ElementTree as ET


def create_BkAl_Network(klarterxtganz,datenpunkt,networks,typ_flag):
	
	network = ET.SubElement(networks, "network")
	network.set("label", typ_flag)
	network.set("comment", klarterxtganz)
	network.set("row", "4")
	network.set("column", "0")
	network.set("commented", "0")
	
	row1 = ET.SubElement(network, "row")
	
	empty1 = ET.SubElement(row1, "empty")
	functionblock1 =ET.SubElement(row1,"functionblock")
	functionblock1.set("position","header")
	functionblock1.set("name",datenpunkt)
	functionblock1.set("type","BkAl")
	empty2 = ET.SubElement(row1, "empty")
	
	row2=ET.SubElement(network,"row")
	
	contact1=ET.SubElement(row2,"contact")
	
	if "STOE100" in datenpunkt:
		contact1.set("name","M_"+datenpunkt)
		contact1.set("type","open")
	else:
		contact1.set("name","DI_"+datenpunkt)
		contact1.set("type","closed")
	functionblock2 =ET.SubElement(row2, "functionblock")
	functionblock2.set("position","top")
	functionblock2.set("type","BkAl")
	
	input1=ET.SubElement(functionblock2,"input")
	input1.set("name","Al")
	
	output1=ET.SubElement(functionblock2,"output")
	output1.set("name","Ausl")
	empty3 = ET.SubElement(row2, "empty")
	
	row3=ET.SubElement(network,"row")
	
	contact2=ET.SubElement(row3,"contact")
	contact2.set("type","open")
	contact2.set("name","QUITTIERUNG")
	
	functionblock3 =ET.SubElement(row3, "functionblock")
	functionblock3.set("position","middle")
	functionblock3.set("type","BkAl")
	
	input2=ET.SubElement(functionblock3,"input")
	input2.set("name","Quit")
	
	output2=ET.SubElement(functionblock3,"output")
	output2.set("name","AlMk")

	coil1=ET.SubElement(row3,"coil")
	coil1.set("type","open")
	coil1.set("name",datenpunkt+"_AlMk")
	
	
	row4 = ET.SubElement(network, "row")
	
	empty5 = ET.SubElement(row4, "empty")
	functionblock4 =ET.SubElement(row4,"functionblock")
	functionblock4.set("position","bottom")
	functionblock4.set("type","BkAl")
	
	output3=ET.SubElement(functionblock4,"output")
	output3.set("name","SyErr")
	empty6 = ET.SubElement(row4, "empty")
	
    
	#return ET.tostring(network, encoding='unicode')





















