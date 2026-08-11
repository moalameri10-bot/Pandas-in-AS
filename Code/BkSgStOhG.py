import xml.etree.ElementTree as ET


def create_BkSgSt_OhG_Network(klarterxtganz,datenpunkt,networks,
						  signal_art_typ,ist_wert,typ_flag):
	
	network = ET.SubElement(networks, "network")
	network.set("label", typ_flag)
	network.set("comment", klarterxtganz)
	network.set("row", "6")
	network.set("column", "0")
	network.set("commented", "0")
	
	row1 = ET.SubElement(network, "row")
	
	empty1 = ET.SubElement(row1, "empty")
	
	functionblock1 =ET.SubElement(row1,"functionblock")
	functionblock1.set("position","header")
	functionblock1.set("name",datenpunkt)
	functionblock1.set("type","BkSgSt")
	
	empty2 = ET.SubElement(row1, "empty")
	empty3 = ET.SubElement(row1, "empty")
	empty4 = ET.SubElement(row1, "empty")
	empty5 = ET.SubElement(row1, "empty")
	
	row2=ET.SubElement(network,"row")
	
	analog1=ET.SubElement(row2,"analog")
	analog1.set("type","input")
	analog1.set("name","M_"+datenpunkt)
	
	functionblock2=ET.SubElement(row2, "functionblock")
	functionblock2.set("position","top")
	functionblock2.set("type","BkSgSt")
	
	input1=ET.SubElement(functionblock2,"input")
	input1.set("name","Yr")
	
	output1=ET.SubElement(functionblock2,"output")
	output1.set("name","Y")
	
	line1 = ET.SubElement(row2, "line")
	
	function1=ET.SubElement(row2, "function")
	function1.set("position","top")
	function1.set("type","AOutNorm")
	
	input2=ET.SubElement(function1,"input")
	input2.set("name","In")
	
	output2=ET.SubElement(function1,"output")
	output2.set("name","3")
	
	analog2=ET.SubElement(row2,"analog")
	analog2.set("type","output")
	analog2.set("name","AO_"+datenpunkt)
	
	row3=ET.SubElement(network,"row")
	
	if ist_wert == 1:
		rmv_wert = datenpunkt[:7] + "GxxR" + datenpunkt[11:]
		y_wert = datenpunkt[:7] + "Yxxx" + datenpunkt[11:] + "_Wert"
	else:
		rmv_wert= "FEHLT"

	analog3=ET.SubElement(row3,"analog")
	analog3.set("type","input")
	analog3.set("name",datenpunkt+".Y")
	
	functionblock3=ET.SubElement(row3, "functionblock")
	functionblock3.set("position","middle")
	functionblock3.set("type","BkSgSt")
	
	input3=ET.SubElement(functionblock3,"input")
	input3.set("name","Yist")
	
	output3=ET.SubElement(functionblock3,"output")
	output3.set("name","YrMax")
			
	match signal_art_typ: 
		case 0:
			signal_art = "BITTE BESCHALTEN"
		case 1:
			signal_art = "CONST_AO_Typ_0"
		case 2:
			signal_art = "CONST_AO_Typ_1"
		case 3:
			signal_art = "CONST_AO_Typ_2"
		case _:
			signal_art = "BITTE BESCHALTEN"
		
            
	analog4=ET.SubElement(row3,"analog")
	analog4.set("type","input")
	analog4.set("name",signal_art)

	function2=ET.SubElement(row3, "function")
	function2.set("position","bottom")
	function2.set("type","AOutNorm")

	input5=ET.SubElement(function2,"input")
	input5.set("name","Typ")
	empty12 = ET.SubElement(row3, "empty")

	row4=ET.SubElement(network,"row")
	
	analog5=ET.SubElement(row4,"analog")
	analog5.set("type","input")
	analog5.set("name","50")

	functionblock4=ET.SubElement(row4, "functionblock")
	functionblock4.set("position","middle")
	functionblock4.set("type","BkSgSt")

	input6=ET.SubElement(functionblock4,"input")
	input6.set("name","Hyst")

	output5=ET.SubElement(functionblock4,"output")
	output5.set("name","YrMin")

	empty15 = ET.SubElement(row4, "empty")
	empty16 = ET.SubElement(row4, "empty")
	empty17 = ET.SubElement(row4, "empty")
	empty18 = ET.SubElement(row4, "empty")

	row5=ET.SubElement(network,"row")

	analog6=ET.SubElement(row5,"analog")
	analog6.set("type","input")
	analog6.set("name","0")

	functionblock5=ET.SubElement(row5, "functionblock")
	functionblock5.set("position","middle")
	functionblock5.set("type","BkSgSt")

	input7=ET.SubElement(functionblock5,"input")
	input7.set("name","Lfz")

	output6=ET.SubElement(functionblock5,"output")
	output6.set("name","Rmv")

	empty19 = ET.SubElement(row5, "empty")
	empty20 = ET.SubElement(row5, "empty")
	empty21 = ET.SubElement(row5, "empty")
	empty22 = ET.SubElement(row5, "empty")

	row6=ET.SubElement(network,"row")

	empty23 = ET.SubElement(row6, "empty")

	functionblock7=ET.SubElement(row6, "functionblock")
	functionblock7.set("position","bottom")
	functionblock7.set("type","BkSgSt")
 
	output7=ET.SubElement(functionblock7,"output")
	output7.set("name","SyErr")

	empty24 = ET.SubElement(row6, "empty")
	empty25 = ET.SubElement(row6, "empty")
	empty26 = ET.SubElement(row6, "empty")
	empty27 = ET.SubElement(row6, "empty")

	#return ET.tostring(network, encoding='unicode')











	





	
	
	
	
	
	

	