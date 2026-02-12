```mermaid
graph TD
    %% --- GROUND STATION ---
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
        Gimbal["Gimbal Camera"]
        FPV_Cam["Foxeer T-Rex"]
        VTX["Rush Tank Solo"]
        Ant_TX["Foxeer Lollipop TX"]
    end

    %% --- CONTROL LINK ---
    TX16S -.-> |"Wireless / 2.4GHz ELRS"| RP4TD
    RP4TD --> |"4-wire / CRSF Protocol"| Cube

    %% --- VIDEO PATH (PILOT) ---
    FPV_Cam --> |"3-wire / Analog Video"| VTX
    VTX --- |"SMA / RF Signal"| Ant_TX
    Ant_TX -.-> |"Wireless / 5.8GHz RF"| Ant_RX
    Ant_RX --- |"SMA / RF Signal"| VRX
    VRX --> |"AV Cable / CVBS Signal"| Grabber
    Grabber --> |"USB Port / UVC Class"| Laptop

    %% --- DATA & AI BACKBONE ---
    Jetson <--> |"3-wire / MAVLink 2.0"| Cube
    Here4 <--> |"4-wire / DroneCAN"| Cube
    Gimbal <--> |"Ethernet / RTSP Stream"| Jetson
    Jetson -.-> |"WiFi-LTE / Telemetry"| Laptop
```
