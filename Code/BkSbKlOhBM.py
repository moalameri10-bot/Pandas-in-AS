import xml.etree.ElementTree as ET


def create_BkSbKlOhBM_Network(klarterxtganz, datenpunkt, networks, typ_flag):
    """Erzeugt die Klappenvariante entsprechend der Cyclic.ld-Vorlage."""

    network = ET.SubElement(networks, "network")
    network.set("label", typ_flag)
    network.set("comment", klarterxtganz)
    network.set("row", "7")
    network.set("column", "0")
    network.set("commented", "0")

    row1 = ET.SubElement(network, "row")

    empty1 = ET.SubElement(row1, "empty")

    functionblock1 = ET.SubElement(row1, "functionblock")
    functionblock1.set("position", "header")
    functionblock1.set("name", datenpunkt)
    functionblock1.set("type", "BkSbKl")

    empty2 = ET.SubElement(row1, "empty")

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

    coil1 = ET.SubElement(row2, "coil")
    coil1.set("type", "open")
    coil1.set("name", "DO_" + datenpunkt)

    row3 = ET.SubElement(network, "row")

    contact2 = ET.SubElement(row3, "contact")
    contact2.set("type", "closed")
    contact2.set("name", datenpunkt + ".S1")

    functionblock3 = ET.SubElement(row3, "functionblock")
    functionblock3.set("position", "middle")
    functionblock3.set("type", "BkSbKl")

    input2 = ET.SubElement(functionblock3, "input")
    input2.set("name", "Rmg0")

    output2 = ET.SubElement(functionblock3, "output")
    output2.set("name", "Rmv")

    empty3 = ET.SubElement(row3, "empty")

    row4 = ET.SubElement(network, "row")

    contact3 = ET.SubElement(row4, "contact")
    contact3.set("type", "open")
    contact3.set("name", datenpunkt + ".S1")

    functionblock4 = ET.SubElement(row4, "functionblock")
    functionblock4.set("position", "middle")
    functionblock4.set("type", "BkSbKl")

    input3 = ET.SubElement(functionblock4, "input")
    input3.set("name", "Rmg1")

    output3 = ET.SubElement(functionblock4, "output")
    output3.set("name", "SyErr")

    empty4 = ET.SubElement(row4, "empty")

    row5 = ET.SubElement(network, "row")

    analog1 = ET.SubElement(row5, "analog")
    analog1.set("type", "input")
    analog1.set("name", "0")

    functionblock5 = ET.SubElement(row5, "functionblock")
    functionblock5.set("position", "middle")
    functionblock5.set("type", "BkSbKl")

    input4 = ET.SubElement(functionblock5, "input")
    input4.set("name", "Lfz")

    empty5 = ET.SubElement(row5, "empty")

    row6 = ET.SubElement(network, "row")

    empty6 = ET.SubElement(row6, "empty")

    functionblock6 = ET.SubElement(row6, "functionblock")
    functionblock6.set("position", "middle")
    functionblock6.set("type", "BkSbKl")

    input5 = ET.SubElement(functionblock6, "input")
    input5.set("name", "Stoe")

    empty7 = ET.SubElement(row6, "empty")

    row7 = ET.SubElement(network, "row")

    empty8 = ET.SubElement(row7, "empty")

    functionblock7 = ET.SubElement(row7, "functionblock")
    functionblock7.set("position", "bottom")
    functionblock7.set("type", "BkSbKl")

    input6 = ET.SubElement(functionblock7, "input")
    input6.set("name", "StoeA")

    empty9 = ET.SubElement(row7, "empty")
