import xml.etree.ElementTree as ET


def create_BkSgSt_Network(klarterxtganz,datenpunkt,networks,
						  signal_art_typ,ist_wert,typ_flag):
	
	network = ET.SubElement(networks, "network")
	network.set("label", typ_flag)
	network.set("comment", klarterxtganz)
	network.set("row", "9")
	network.set("column", "0")
	network.set("commented", "0")
	
	row1 = ET.SubElement(network, "row")
	
	empty2 = ET.SubElement(row1, "empty")
	empty3 = ET.SubElement(row1, "empty")
	empty4 = ET.SubElement(row1, "empty")
	
	functionblock1 =ET.SubElement(row1,"functionblock")
	functionblock1.set("position","header")
	functionblock1.set("name",datenpunkt)
	functionblock1.set("type","BkSgSt")
	
	empty5 = ET.SubElement(row1, "empty")
	empty6 = ET.SubElement(row1, "empty")
	empty7 = ET.SubElement(row1, "empty")
	empty8 = ET.SubElement(row1, "empty")
	
	row2=ET.SubElement(network,"row")
	
	empty10 = ET.SubElement(row2, "empty")
	empty11 = ET.SubElement(row2, "empty")
	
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
	output2.set("name","")

	analog2=ET.SubElement(row2,"coil")
	analog2.set("type","output")
	analog2.set("name","AO_"+datenpunkt)
	
	
	
	if ist_wert == 1:
		
		rmv_wert = datenpunkt[:7] + "GxxR" + datenpunkt[11:]
		y_wert = datenpunkt[:7] + "Yxxx" + datenpunkt[11:] + "_Wert"
		row3=ET.SubElement(network,"row")
		analog3=ET.SubElement(row3,"analog")
		analog3.set("type","input")
		analog3.set("name",y_wert)
		
		function2=ET.SubElement(row3, "function")
		function2.set("position","topbottom")
		function2.set("type","INT_TO_UINT")
		
		input3=ET.SubElement(function2,"input")
		input3.set("name","IN")
		
		output3=ET.SubElement(function2,"output")
		output3.set("name","6")
				
		functionblock3=ET.SubElement(row3, "functionblock")
		functionblock3.set("position","middle")
		functionblock3.set("type","BkSgSt")

		input4=ET.SubElement(functionblock3,"input")
		input4.set("name","Yist")

		output4=ET.SubElement(functionblock3,"output")
		output4.set("name","YrMax")

		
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

		function3=ET.SubElement(row3, "function")
		function3.set("position","bottom")
		function3.set("type","AOutNorm")

		input5=ET.SubElement(function3,"input")
		input5.set("name","Typ")
		empty12 = ET.SubElement(row3, "empty")

		row4=ET.SubElement(network,"row")
		
		empty13 = ET.SubElement(row4, "empty")
		empty14 = ET.SubElement(row4, "empty")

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

		empty19 = ET.SubElement(row5, "empty")
		empty20 = ET.SubElement(row5, "empty")
		empty21 = ET.SubElement(row5, "empty")

		functionblock5=ET.SubElement(row5, "functionblock")
		functionblock5.set("position","middle")
		functionblock5.set("type","BkSgSt")

		empty22 = ET.SubElement(row5, "empty")

		functionblock6=ET.SubElement(row5, "functionblock")
		functionblock6.set("position","header")
		functionblock6.set("name",rmv_wert)
		functionblock6.set("type","BkAl")

		empty23 = ET.SubElement(row5, "empty")

		row6=ET.SubElement(network,"row")

		empty24 = ET.SubElement(row6, "empty")
		empty25 = ET.SubElement(row6, "empty")

		analog6=ET.SubElement(row6,"analog")
		analog6.set("type","input")
		analog6.set("name","0")

		functionblock7=ET.SubElement(row6, "functionblock")
		functionblock7.set("position","middle")
		functionblock7.set("type","BkSgSt")

		input7=ET.SubElement(functionblock7,"input")
		input7.set("name","Lfz")

		output6=ET.SubElement(functionblock7,"output")
		output6.set("name","Rmv")

		line2 = ET.SubElement(row6, "line")

		functionblock8=ET.SubElement(row6, "functionblock")
		functionblock8.set("position","top")
		functionblock8.set("type","BkAl")

		input8=ET.SubElement(functionblock8,"input")
		input8.set("name","Al")

		output7=ET.SubElement(functionblock8,"output")
		output7.set("name","Ausl")

		empty26 = ET.SubElement(row6, "empty")

		row7=ET.SubElement(network,"row")

		empty27 = ET.SubElement(row7, "empty")
		empty28 = ET.SubElement(row7, "empty")
		empty29 = ET.SubElement(row7, "empty")

		functionblock9=ET.SubElement(row7, "functionblock")
		functionblock9.set("position","bottom")
		functionblock9.set("type","BkSgSt")

		output8=ET.SubElement(functionblock9,"output")
		output8.set("name","SyErr")

		empty30 = ET.SubElement(row7, "empty")

		functionblock10=ET.SubElement(row7, "functionblock")
		functionblock10.set("position","middle")
		functionblock10.set("type","BkAl")

		output9=ET.SubElement(functionblock10,"output")
		output9.set("name","AlMk")

		coil1 = ET.SubElement(row7,"coil")
		coil1.set("type","open")
		coil1.set("name",datenpunkt[:10]+"R"+datenpunkt[11:]+"_AlMk")

		row8=ET.SubElement(network,"row")

		contact1=ET.SubElement(row8,"contact")
		contact1.set("type","open")
		contact1.set("name","QUITTIERUNG")

		line3 = ET.SubElement(row8, "line")
		line4 = ET.SubElement(row8, "line")
		line5 = ET.SubElement(row8, "line")
		line6 = ET.SubElement(row8, "line")
		line7 = ET.SubElement(row8, "line")

		functionblock11=ET.SubElement(row8, "functionblock")
		functionblock11.set("position","middle")
		functionblock11.set("type","BkAl")

		input9=ET.SubElement(functionblock11,"input")
		input9.set("name","Quit")

		output10=ET.SubElement(functionblock11,"output")
		output10.set("name","SyErr")

		empty32 = ET.SubElement(row8, "empty")

		row9=ET.SubElement(network,"row")

		empty33 = ET.SubElement(row9, "empty")
		empty34 = ET.SubElement(row9, "empty")
		empty35 = ET.SubElement(row9, "empty")
		empty36 = ET.SubElement(row9, "empty")
		empty37 = ET.SubElement(row9, "empty")
		empty38 = ET.SubElement(row9, "empty")

		functionblock12=ET.SubElement(row9, "functionblock")
		functionblock12.set("position","bottom")
		functionblock12.set("type","BkAl")

		empty39 = ET.SubElement(row9, "empty")		
	else:
		rmv_wert= "FEHLT"

		y_wert = datenpunkt + ".Y"

		# Row 3: Yist, YrMax und Ausgangsnormierung
		row3 = ET.SubElement(network, "row")

		analog3 = ET.SubElement(row3, "analog")
		analog3.set("type", "input")
		analog3.set("name", y_wert)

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


		# Row 4: Hysterese und YrMin
		row4 = ET.SubElement(network, "row")

		analog5 = ET.SubElement(row4, "analog")
		analog5.set("type", "input")
		analog5.set("name", "50")

		functionblock4 = ET.SubElement(row4, "functionblock")
		functionblock4.set("position", "middle")
		functionblock4.set("type", "BkSgSt")

		input6 = ET.SubElement(functionblock4, "input")
		input6.set("name", "Hyst")

		output5 = ET.SubElement(functionblock4, "output")
		output5.set("name", "YrMin")

		empty13 = ET.SubElement(row4, "empty")
		empty14 = ET.SubElement(row4, "empty")
		empty15 = ET.SubElement(row4, "empty")
		empty16 = ET.SubElement(row4, "empty")


		# Row 5: Laufzeit und Rückmeldeverzug
		row5 = ET.SubElement(network, "row")

		analog6 = ET.SubElement(row5, "analog")
		analog6.set("type", "input")
		analog6.set("name", "0")

		functionblock5 = ET.SubElement(row5, "functionblock")
		functionblock5.set("position", "middle")
		functionblock5.set("type", "BkSgSt")

		input7 = ET.SubElement(functionblock5, "input")
		input7.set("name", "Lfz")

		output6 = ET.SubElement(functionblock5, "output")
		output6.set("name", "Rmv")

		empty17 = ET.SubElement(row5, "empty")
		empty18 = ET.SubElement(row5, "empty")
		empty19 = ET.SubElement(row5, "empty")
		empty20 = ET.SubElement(row5, "empty")


		# Row 6: Systemfehler
		row6 = ET.SubElement(network, "row")

		empty21 = ET.SubElement(row6, "empty")

		functionblock6 = ET.SubElement(row6, "functionblock")
		functionblock6.set("position", "bottom")
		functionblock6.set("type", "BkSgSt")

		output7 = ET.SubElement(functionblock6, "output")
		output7.set("name", "SyErr")

		empty22 = ET.SubElement(row6, "empty")
		empty23 = ET.SubElement(row6, "empty")
		empty24 = ET.SubElement(row6, "empty")
		empty25 = ET.SubElement(row6, "empty")
		

		#return ET.tostring(network, encoding='unicode')











		





		
		
		
		
		
		

		