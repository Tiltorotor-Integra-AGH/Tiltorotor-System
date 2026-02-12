```mermaid
graph TD
    %% --- GROUND UNIT ---
    subgraph GCS ["GROUND STATION"]
        TX16S["RadioMaster TX16S MKII"]
        Laptop["Laptop - Mission Planner"]
        VRX["RC832 Receiver"]
        Grabber["USB Video Grabber"]
        Ant_RX["Foxeer Lollipop RX"]
    end

    %% --- AIR UNIT ---
    subgraph Drone ["TILTROTOR AIR UNIT"]
        Jetson["Jetson Orin Nano"]
        Cube["Cube Orange+"]
        Here4["Here 4 GNSS"]
        RP4TD["RadioMaster RP4TD"]
        FPV_Cam["Foxeer T-Rex"]
        VTX["Rush Tank Solo"]
        Ant_TX["Foxeer Lollipop TX"]
        Gimbal["Gimbal Camera"]
    end

    %% --- CONNECTIONS ---
    
    %% Control Path
    TX16S -.-> |"ELRS 2.4GHz"| RP4TD
    RP4TD --> |"CRSF"| Cube

    %% Video Path
    FPV_Cam --> VTX
    VTX --- Ant_TX
    Ant_TX -.-> |"5.8GHz"| Ant_RX
    Ant_RX --- VRX
    VRX --> |"AV"| Grabber
    Grabber --> |"USB"| Laptop

    %% Data Path
    Jetson <--> |"MAVLink"| Cube
    Here4 <--> |"DroneCAN"| Cube
    Gimbal <--> |"Ethernet"| Jetson
    Jetson -.-> |"WiFi/4G"| Laptop
```
