import xml.etree.ElementTree as ET


def create_BkSbKlOhOe_Network(klarterxtganz, datenpunkt, networks, typ_flag, rmv, constantelfz):
    """Erzeugt die Klappenvariante entsprechend der Cyclic.ld-Vorlage."""

    if rmv == 1:
        rmv_wert = datenpunkt[:7] + "SBxR" + datenpunkt[11:]
    else:
        rmv_wert = "BITTE BESCHALTEN"
    bm0 = datenpunkt[:7] + "BMxx" + datenpunkt[11:-3] + str(int(datenpunkt[-3:]) + 1).zfill(3) + "_Wert"
    bm1 = datenpunkt[:7] + "BMxx" + datenpunkt[11:] + "_Wert"

    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "10")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")

    functionblock1 = ET.SubElement(row1, "functionblock")
    functionblock1.set("position", "header")
    functionblock1.set("name", datenpunkt)
    functionblock1.set("type", "BkSbKl")

    empty2 = ET.SubElement(row1, "empty")

    empty3 = ET.SubElement(row1, "empty")

    empty4 = ET.SubElement(row1, "empty")

    empty5 = ET.SubElement(row1, "empty")

    row2 = ET.SubElement(network, "row")

    contact1 = ET.SubElement(row2, "contact")
    contact1.set("type", "open")
    contact1.set("name", "M_" + datenpunkt)

    functionblock2 = ET.SubElement(row2, "functionblock")
    functionblock2.set("position", "top")
    functionblock2.set("type", "BkSbKl")

    input1 = ET.SubElement(functionblock2, "input")
    input1.set("name", "Frg")

    output1 = ET.SubElement(functionblock2, "output")
    output1.set("name", "S1")

    line1 = ET.SubElement(row2, "line")

    line2 = ET.SubElement(row2, "line")

    line3 = ET.SubElement(row2, "line")

    coil1 = ET.SubElement(row2, "coil")
    coil1.set("type", "open")
    coil1.set("name", "DO_" + datenpunkt)

    row3 = ET.SubElement(network, "row")

    empty6 = ET.SubElement(row3, "empty")

    functionblock3 = ET.SubElement(row3, "functionblock")
    functionblock3.set("position", "middle")
    functionblock3.set("type", "BkSbKl")

    empty7 = ET.SubElement(row3, "empty")

    functionblock4 = ET.SubElement(row3, "functionblock")
    functionblock4.set("position", "header")
    functionblock4.set("name", rmv_wert)
    functionblock4.set("type", "BkAl")

    empty8 = ET.SubElement(row3, "empty")

    row4 = ET.SubElement(network, "row")

    contact2 = ET.SubElement(row4, "contact")
    contact2.set("type", "open")
    contact2.set("name", bm0)

    functionblock5 = ET.SubElement(row4, "functionblock")
    functionblock5.set("position", "middle")
    functionblock5.set("type", "BkSbKl")

    input2 = ET.SubElement(functionblock5, "input")
    input2.set("name", "Rmg0")

    output2 = ET.SubElement(functionblock5, "output")
    output2.set("name", "Rmv")

    line4 = ET.SubElement(row4, "line")

    functionblock6 = ET.SubElement(row4, "functionblock")
    functionblock6.set("position", "top")
    functionblock6.set("type", "BkAl")

    input3 = ET.SubElement(functionblock6, "input")
    input3.set("name", "Al")

    output3 = ET.SubElement(functionblock6, "output")
    output3.set("name", "Ausl")

    empty9 = ET.SubElement(row4, "empty")

    row5 = ET.SubElement(network, "row")

    contact3 = ET.SubElement(row5, "contact")
    contact3.set("type", "open")
    contact3.set("name", bm1)

    functionblock7 = ET.SubElement(row5, "functionblock")
    functionblock7.set("position", "middle")
    functionblock7.set("type", "BkSbKl")

    input4 = ET.SubElement(functionblock7, "input")
    input4.set("name", "Rmg1")

    output4 = ET.SubElement(functionblock7, "output")
    output4.set("name", "SyErr")

    empty10 = ET.SubElement(row5, "empty")

    functionblock8 = ET.SubElement(row5, "functionblock")
    functionblock8.set("position", "middle")
    functionblock8.set("type", "BkAl")

    output5 = ET.SubElement(functionblock8, "output")
    output5.set("name", "AlMk")

    empty11 = ET.SubElement(row5, "empty")

    row6 = ET.SubElement(network, "row")

    analog1 = ET.SubElement(row6, "analog")
    analog1.set("type", "input")
    analog1.set("name", constantelfz)

    functionblock9 = ET.SubElement(row6, "functionblock")
    functionblock9.set("position", "middle")
    functionblock9.set("type", "BkSbKl")

    input5 = ET.SubElement(functionblock9, "input")
    input5.set("name", "Lfz")

    empty12 = ET.SubElement(row6, "empty")

    functionblock10 = ET.SubElement(row6, "functionblock")
    functionblock10.set("position", "middle")
    functionblock10.set("type", "BkAl")

    output6 = ET.SubElement(functionblock10, "output")
    output6.set("name", "SyErr")

    empty13 = ET.SubElement(row6, "empty")

    row7 = ET.SubElement(network, "row")

    empty14 = ET.SubElement(row7, "empty")

    functionblock11 = ET.SubElement(row7, "functionblock")
    functionblock11.set("position", "middle")
    functionblock11.set("type", "BkSbKl")

    input6 = ET.SubElement(functionblock11, "input")
    input6.set("name", "Stoe")

    empty15 = ET.SubElement(row7, "empty")

    functionblock12 = ET.SubElement(row7, "functionblock")
    functionblock12.set("position", "middle")
    functionblock12.set("type", "BkAl")

    empty16 = ET.SubElement(row7, "empty")

    row8 = ET.SubElement(network, "row")

    empty17 = ET.SubElement(row8, "empty")

    functionblock13 = ET.SubElement(row8, "functionblock")
    functionblock13.set("position", "bottom")
    functionblock13.set("type", "BkSbKl")

    input7 = ET.SubElement(functionblock13, "input")
    input7.set("name", "StoeA")

    empty18 = ET.SubElement(row8, "empty")

    functionblock14 = ET.SubElement(row8, "functionblock")
    functionblock14.set("position", "middle")
    functionblock14.set("type", "BkAl")

    empty19 = ET.SubElement(row8, "empty")

    row9 = ET.SubElement(network, "row")

    contact4 = ET.SubElement(row9, "contact")
    contact4.set("type", "open")
    contact4.set("name", "QUITTIERUNG")

    line5 = ET.SubElement(row9, "line")

    line6 = ET.SubElement(row9, "line")

    line7 = ET.SubElement(row9, "line")

    functionblock15 = ET.SubElement(row9, "functionblock")
    functionblock15.set("position", "middle")
    functionblock15.set("type", "BkAl")

    input8 = ET.SubElement(functionblock15, "input")
    input8.set("name", "Quit")

    empty20 = ET.SubElement(row9, "empty")

    row10 = ET.SubElement(network, "row")

    empty21 = ET.SubElement(row10, "empty")

    empty22 = ET.SubElement(row10, "empty")

    empty23 = ET.SubElement(row10, "empty")

    empty24 = ET.SubElement(row10, "empty")

    functionblock16 = ET.SubElement(row10, "functionblock")
    functionblock16.set("position", "bottom")
    functionblock16.set("type", "BkAl")

    empty25 = ET.SubElement(row10, "empty")
