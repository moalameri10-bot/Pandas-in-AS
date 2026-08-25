1. AI : Version = "1.2.0.0"
2. AO : Version = "1.3.0.0"
3. AT : Version = "1.4.0.0"
4. DI : Version = "1.4.0.0"
5. DO : Version = "1.5.0.0"
6. BR9300 : Version = "1.3.0.0"
7. BT9100 :  Version = "1.3.0.0"

* zu jedem Modul muss :-
  <Module Name="Karte-Typ+Modul-Nr." Type="Karte" Version="von-oben">
    <Connection Connector="SS1" TargetModule="X20TB12(Buchstaben)" TargetConnector="SS" />
    <Connection Connector="SL" TargetModule="X20BM11(die selbe Buchstabe)" TargetConnector="SL1" />
  </Module>

* dazu noch 
  <Module Name="X20TB12(die selbe Buchstabe)" Type="X20TB12" Version="1.0.0.0" />

* das auch 

    <Module Name="X20BM11(die selbe Buchstabe)" Type="X20BM11" Version="1.1.0.0">
    <Connection Connector="X2X1" TargetModule="X20BM11(die vorherige Buchstabe)" TargetConnector="X2X2" />

* Buchstaben Zuordnung orintiert sich an Modul-Nr.

* bei Rack-Wechsel muss resiever und Transmitter eingefügt werden (1 auf 2 -> T:KF99 und R:KF100)

   
  * Transmitter 
  <Module Name="X20BT9100-KF99" Type="X20BT9100" Version="1.3.0.0">
    <Connection Connector="SS1" TargetModule="X20TB12d" TargetConnector="SS" />
    <Connection Connector="SL" TargetModule="X20BM11d" TargetConnector="SL1" />
  </Module>

  und 
   <Module Name="X20TB12d" Type="X20TB12" Version="1.0.0.0" />

  und   

    <Module Name="X20BM11d" Type="X20BM11" Version="1.1.0.0">
    <Connection Connector="X2X1" TargetModule="X20BM11c('modul vorher')" TargetConnector="X2X2" />

  * Resiever 
  <Module Name="X20BR9300-KF100" Type="X20BR9300" Version="1.3.0.0">
    <Connection Connector="SS1" TargetModule="X20TB12e" TargetConnector="SS" />
    <Connection Connector="SL" TargetModule="X20BM01" TargetConnector="SL1" />
    <Connection Connector="X2X1" TargetModule="X20BT9100-KF99('Transmitter Name')" TargetConnector="X2X1">
      <Cable Type="X2XCable" Length="10" Version="1.0.0.3" />
    </Connection>
  </Module>

  und 
    <Module Name="X20TB12e" Type="X20TB12" Version="1.0.0.0" />
    
  und 
    <Module Name="X20BM01" Type="X20BM01" Version="2.2.0.0" />  //Achtung hier BM01 nicht BM11 und diese bekommt kein Connector

