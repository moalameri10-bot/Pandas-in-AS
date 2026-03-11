import xml.etree.ElementTree as ET


def create_BkZl_Network(klarterxtganz,datenpunkt,networks,typ_flag,bm):
	
	network = ET.SubElement(networks, "network")
	network.set("label", typ_flag)
	network.set("comment", klarterxtganz)
	network.set("row", "5")
	network.set("column", "0")
	network.set("commented", "0")
	
	row1 = ET.SubElement(network, "row")
	
	empty1 = ET.SubElement(row1, "empty")
	empty2 = ET.SubElement(row1, "empty")
	functionblock1 =ET.SubElement(row1,"functionblock")
	functionblock1.set("position","header")
	functionblock1.set("name",datenpunkt)
	functionblock1.set("type","BkZl")
	empty3 = ET.SubElement(row1, "empty")
	
	row2=ET.SubElement(network,"row")
	if bm == 1 : 
		zaelereringang = datenpunkt[:7] + "BMxx" + datenpunkt[11:]+".Wert"
	else :
		zaelereringang = datenpunkt[:7] + "SBxx" + datenpunkt[11:]+".S1"

	contact1=ET.SubElement(row2,"contact")
	contact1.set("type","open")
	contact1.set("name",zaelereringang)
	
	contact2=ET.SubElement(row2,"contact")
	contact2.set("type","open")
	contact2.set("name","MINUTENTAKT")
	
	functionblock2 =ET.SubElement(row2, "functionblock")
	functionblock2.set("position","top")
	functionblock2.set("type","BkZl")
	
	input1=ET.SubElement(functionblock2,"input")
	input1.set("name","Imp")
	
	output1=ET.SubElement(functionblock2,"output")
	output1.set("name","Wert")
	empty4 = ET.SubElement(row2, "empty")
	
	row3=ET.SubElement(network,"row")
	
	empty5 = ET.SubElement(row3, "empty")
	analog1=ET.SubElement(row3,"analog")
	analog1.set("type","input")
	analog1.set("name","1")
	
	functionblock3 =ET.SubElement(row3, "functionblock")
	functionblock3.set("position","middle")
	functionblock3.set("type","BkZl")
	
	input2=ET.SubElement(functionblock3,"input")
	input2.set("name","Fakt")
	
	output2=ET.SubElement(functionblock3,"output")
	output2.set("name","RstW")
	empty6 = ET.SubElement(row3, "empty")
	
    
	row4=ET.SubElement(network,"row")
	
	empty7 = ET.SubElement(row4, "empty")
	analog2=ET.SubElement(row4,"analog")
	analog2.set("type","input")
	analog2.set("name","60")
	
	functionblock4 =ET.SubElement(row4, "functionblock")
	functionblock4.set("position","middle")
	functionblock4.set("type","BkZl")
	
	input3=ET.SubElement(functionblock4,"input")
	input3.set("name","Teil")
	
	output3=ET.SubElement(functionblock4,"output")
	output3.set("name","WgOG")
	empty8 = ET.SubElement(row4, "empty")
	


	row5 = ET.SubElement(network, "row")
	
	empty9 = ET.SubElement(row5, "empty")
	empty10 = ET.SubElement(row5, "empty")
	functionblock5 =ET.SubElement(row5,"functionblock")
	functionblock5.set("position","bottom")
	functionblock5.set("type","BkZl")
	
	input4=ET.SubElement(functionblock5,"input")
	input4.set("name","Reset")
	
	output4=ET.SubElement(functionblock5,"output")
	output4.set("name","SyErr")
	empty11 = ET.SubElement(row5, "empty")
	
    
	#return ET.tostring(network, encoding='unicode')