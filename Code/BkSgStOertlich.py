import xml.etree.ElementTree as ET


def create_BkSgSt_Oertlich_Network(klarterxtganz, datenpunkt, networks,
							  signal_art_typ,ist_wert,typ_flag,constantelfz):
	
	network = ET.SubElement(networks, "network")
	network.set("label", typ_flag)
	network.set("comment", klarterxtganz)
	network.set("row", "10")
	network.set("column", "0")
	network.set("commented", "0")
	
	row1 = ET.SubElement(network, "row")
	
	empty1 = ET.SubElement(row1, "empty")
	empty2 = ET.SubElement(row1, "empty")
	empty3 = ET.SubElement(row1, "empty")
	empty4 = ET.SubElement(row1, "empty")
	
	functionblock1 = ET.SubElement(row1, "functionblock")
	functionblock1.set("position", "header")
	functionblock1.set("name", datenpunkt)
	functionblock1.set("type", "BkSgSt")
	
	empty5 = ET.SubElement(row1, "empty")
	empty6 = ET.SubElement(row1, "empty")
	empty7 = ET.SubElement(row1, "empty")
	empty8 = ET.SubElement(row1, "empty")
	
	row2 = ET.SubElement(network, "row")
	
	empty9 = ET.SubElement(row2, "empty")
	empty10 = ET.SubElement(row2, "empty")
	empty11 = ET.SubElement(row2, "empty")

	analog1 = ET.SubElement(row2, "analog")
	analog1.set("type", "input")
	analog1.set("name", "M_" + datenpunkt)

	functionblock2 = ET.SubElement(row2, "functionblock")
	functionblock2.set("position", "top")
	functionblock2.set("type", "BkSgSt")

	input1 = ET.SubElement(functionblock2, "input")
	input1.set("name", "Yr")

	output1 = ET.SubElement(functionblock2, "output")
	output1.set("name", "Y")

	line1 = ET.SubElement(row2, "line")

	function1 = ET.SubElement(row2, "function")
	function1.set("position", "top")
	function1.set("type", "AOutNorm")

	input2 = ET.SubElement(function1, "input")
	input2.set("name", "In")

	output2 = ET.SubElement(function1, "output")
	output2.set("name", "3")

	analog2 = ET.SubElement(row2, "analog")
	analog2.set("type", "output")
	analog2.set("name", "AO_" + datenpunkt)
	
	row3 = ET.SubElement(network, "row")
	
	if ist_wert == 1:
		rmv_wert = datenpunkt[:7] + "GxxR" + datenpunkt[11:]
		y_wert = datenpunkt[:7] + "Yxxx" + datenpunkt[11:] + "_Wert"
	else:
		rmv_wert = "FEHLT"
		y_wert = "FEHLT"

	analog3 = ET.SubElement(row3, "analog")
	analog3.set("type", "input")
	analog3.set("name", y_wert)
	
	function2 = ET.SubElement(row3, "function")
	function2.set("position", "topbottom")
	function2.set("type", "INT_TO_UINT")
	
	input3 = ET.SubElement(function2, "input")
	input3.set("name", "IN")
	
	output3 = ET.SubElement(function2, "output")
	output3.set("name", "6")
	
	line2 = ET.SubElement(row3, "line")
			
	functionblock3 = ET.SubElement(row3, "functionblock")
	functionblock3.set("position", "middle")
	functionblock3.set("type", "BkSgSt")

	input4 = ET.SubElement(functionblock3, "input")
	input4.set("name", "Yist")

	output4 = ET.SubElement(functionblock3, "output")
	output4.set("name", "YrMax")
	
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

	analog4 = ET.SubElement(row3, "analog")
	analog4.set("type", "input")
	analog4.set("name", signal_art)

	function3 = ET.SubElement(row3, "function")
	function3.set("position", "bottom")
	function3.set("type", "AOutNorm")

	input5 = ET.SubElement(function3, "input")
	input5.set("name", "Typ")
	empty12 = ET.SubElement(row3, "empty")
	
	row4=ET.SubElement(network,"row")
	
	empty13 = ET.SubElement(row4, "empty")
	empty14 = ET.SubElement(row4, "empty")
	empty15 = ET.SubElement(row4, "empty")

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

	empty16 = ET.SubElement(row4, "empty")
	empty17 = ET.SubElement(row4, "empty")
	empty18 = ET.SubElement(row4, "empty")
	empty19 = ET.SubElement(row4, "empty")
	
	row5=ET.SubElement(network,"row")

	empty20 = ET.SubElement(row5, "empty")
	empty21 = ET.SubElement(row5, "empty")
	empty22 = ET.SubElement(row5, "empty")
	empty23 = ET.SubElement(row5, "empty")

	functionblock5=ET.SubElement(row5, "functionblock")
	functionblock5.set("position","middle")
	functionblock5.set("type","BkSgSt")

	empty24 = ET.SubElement(row5, "empty")

	functionblock6=ET.SubElement(row5, "functionblock")
	functionblock6.set("position","header")
	functionblock6.set("name",rmv_wert)
	functionblock6.set("type","BkAl")

	empty25 = ET.SubElement(row5, "empty")
	
	row6=ET.SubElement(network,"row")

	contact1 = ET.SubElement(row6, "contact")
	contact1.set("type", "open")
	contact1.set("name",datenpunkt[:7] + "OExx" + datenpunkt[11:] +"_Wert")

	function4=ET.SubElement(row6, "function")
	function4.set("position","top")
	function4.set("type","SEL")
	
	input7=ET.SubElement(function4,"input")
	input7.set("name","G")

	output7=ET.SubElement(function4,"output")
	output7.set("name","40")

	line3 = ET.SubElement(row6, "line")

	functionblock7=ET.SubElement(row6, "functionblock")
	functionblock7.set("position","middle")
	functionblock7.set("type","BkSgSt")
	
	input8=ET.SubElement(functionblock7,"input")
	input8.set("name","Lfz")

	output8=ET.SubElement(functionblock7,"output")
	output8.set("name","Rmv")
	
	contact2 = ET.SubElement(row6, "contact")
	contact2.set("type", "closed")
	contact2.set("name",datenpunkt[:7] + "OExx" + datenpunkt[11:] + "_Wert")
	
	functionblock8=ET.SubElement(row6, "functionblock")
	functionblock8.set("position","top")
	functionblock8.set("type","BkAl")
	
	input8=ET.SubElement(functionblock8,"input")
	input8.set("name","Al")

	output8=ET.SubElement(functionblock8,"output")
	output8.set("name","Ausl")

	empty26 = ET.SubElement(row6, "empty")
	
    
	row7=ET.SubElement(network,"row")

	analog6=ET.SubElement(row7,"analog")
	analog6.set("type","input")
	analog6.set("name",constantelfz)
	
	function5=ET.SubElement(row7, "function")
	function5.set("position","middle")
	function5.set("type","SEL")
	
	input9=ET.SubElement(function5,"input")
	input9.set("name","IN0")
	
	empty27 = ET.SubElement(row7, "empty")
	
	functionblock9=ET.SubElement(row7, "functionblock")
	functionblock9.set("position","bottom")
	functionblock9.set("type","BkSgSt")
	
	output9=ET.SubElement(functionblock9,"output")
	output9.set("name","SyErr")
	
	empty28 = ET.SubElement(row7, "empty")
	
	functionblock10=ET.SubElement(row7, "functionblock")
	functionblock10.set("position","middle")
	functionblock10.set("type","BkAl")
	
	output10=ET.SubElement(functionblock10,"output")
	output10.set("name","AlMk")
	
	empty29 = ET.SubElement(row7, "empty")
	
	row8=ET.SubElement(network,"row")

	analog7=ET.SubElement(row8,"analog")
	analog7.set("type","input")
	analog7.set("name","0")
	
	function6=ET.SubElement(row8, "function")
	function6.set("position","bottom")
	function6.set("type","SEL")
	
	input9=ET.SubElement(function6,"input")
	input9.set("name","IN1")
	
	empty30 = ET.SubElement(row8, "empty")
	empty31 = ET.SubElement(row8, "empty")
	empty32 = ET.SubElement(row8, "empty")
	empty33 = ET.SubElement(row8, "empty")
	
	functionblock11=ET.SubElement(row8, "functionblock")
	functionblock11.set("position","middle")
	functionblock11.set("type","BkAl")
	
	output11=ET.SubElement(functionblock11,"output")
	output11.set("name","SyErr")
	
	empty34 = ET.SubElement(row8, "empty")
	
	row9=ET.SubElement(network,"row")

	contact1=ET.SubElement(row9,"contact")
	contact1.set("type","open")
	contact1.set("name","QUITTIERUNG")

	line35 = ET.SubElement(row9, "line")
	line36 = ET.SubElement(row9, "line")
	line37 = ET.SubElement(row9, "line")
	line38 = ET.SubElement(row9, "line")
	line39 = ET.SubElement(row9, "line")
	line40 = ET.SubElement(row9, "line")

	functionblock12=ET.SubElement(row9, "functionblock")
	functionblock12.set("position","middle")
	functionblock12.set("type","BkAl")

	input10=ET.SubElement(functionblock12,"input")
	input10.set("name","Quit")

	empty41 = ET.SubElement(row9, "empty")
	
	row10=ET.SubElement(network,"row")
	
	empty42 = ET.SubElement(row10, "empty")
	empty43 = ET.SubElement(row10, "empty")
	empty44 = ET.SubElement(row10, "empty")
	empty45 = ET.SubElement(row10, "empty")
	empty46 = ET.SubElement(row10, "empty")
	empty47 = ET.SubElement(row10, "empty")
	empty48 = ET.SubElement(row10, "empty")
	
	functionblock13=ET.SubElement(row10, "functionblock")
	functionblock13.set("position","bottom")
	functionblock13.set("type","BkAl")
	
	empty49 = ET.SubElement(row10, "empty")


	
    
	

	
