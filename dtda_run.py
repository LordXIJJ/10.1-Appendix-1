
from dtda_evaluation_module import (
    evaluate_virtual_representation,
    evaluate_sequence_planning,
    evaluate_line_balancing,
    evaluate_monitoring_prediction,
    evaluate_visual_verification,
    evaluate_hmi,
    evaluate_sustainability,
    evaluate_communication,
    evaluate_data_management
)
from fpdf import FPDF
import datetime

def generate_dtda_pdf_report(module_scores, filename="DTDA_User_Report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, "Digital Twin Disassembly Assistant (DTDA) Report", ln=True, align='C')
    pdf.ln(10)

    pdf.set_font("Arial", '', 12)
    pdf.cell(200, 10, "User Report", ln=True)
    pdf.cell(200, 10, f"Date: {datetime.date.today()}", ln=True)
    pdf.ln(10)

    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, "Module Evaluations:", ln=True)
    pdf.ln(5)

    pdf.set_font("Arial", '', 12)
    for module, (score, recommendation) in module_scores.items():
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(200, 8, f"{module} - Score: {score}", ln=True)
        pdf.set_font("Arial", '', 12)
        pdf.multi_cell(0, 8, f"Recommendation: {recommendation}", align='L')
        pdf.ln(2)

    pdf.output(filename)
    print(f"PDF report generated: {filename}")

def main():
    print("Welcome to the DTDA CLI Tool!")
    print("Answer the following questions:")

    module_scores = {}

    # Virtual Representation
    tools = input("Enter modeling tools used (comma-separated: CAD, Photogrammetry, LIDAR): ").split(',')
    update_mode = input("Update mode (Static, Event-triggered, Real-time): ")
    sync_freq = input("Synchronization frequency (Manual, Time-interval, Sensor-triggered): ")
    vr = evaluate_virtual_representation([t.strip() for t in tools], update_mode.strip(), sync_freq.strip())
    module_scores["Virtual Representation"] = (vr["DRS"], vr["Recommendation"])

    # Sequence Planning
    sp = evaluate_sequence_planning(
        input("Sequence source (Manual, CAD-based, AI-learned): ").strip(),
        input("Sequence reuse (Fixed, Semi-flexible, Dynamic): ").strip(),
        input("Automation level (Human-guided, Algorithmic): ").strip()
    )
    module_scores["Sequence Planning"] = (sp["SPS"], sp["Recommendation"])

    # Line Balancing
    lb = evaluate_line_balancing(
        input("Workflow structure (Linear, Parallel): ").strip(),
        input("Task allocation method (Manual, Algorithm-based): ").strip(),
        input("Idle time monitoring (No, Occasionally, Continuously): ").strip()
    )
    module_scores["Line Balancing"] = (lb["LBS"], lb["Recommendation"])

    # Monitoring
    monitored = input("Monitored parameters (comma-separated: Force, Vision, Speed, Torque, Temp): ").split(',')
    mp = evaluate_monitoring_prediction(
        [m.strip() for m in monitored],
        input("Fault prediction method (None, Rule-based, ML): ").strip(),
        input("Data logging type (Manual logs, CSV, Cloud, DBMS): ").strip()
    )
    module_scores["Monitoring"] = (mp["MPS"], mp["Recommendation"])

    # Visual Verification
    vv = evaluate_visual_verification(
        input("Confirmation method (Human, Camera-based, AI-assisted): ").strip(),
        input("Object recognition level (No, Partially, Fully): ").strip(),
        input("Technologies used (comma-separated: OpenCV, YOLO, Depth Camera, LLM): ").split(',')
    )
    module_scores["Visual Verification"] = (vv["VVS"], vv["Recommendation"])

    # HMI
    hmi = evaluate_hmi(
        input("UI type (None, Basic UI, Interactive UI): ").strip(),
        input("Real-time control (No, Limited, Yes): ").strip(),
        input("Feedback type (Status-only, Warnings, Suggestions): ").strip()
    )
    module_scores["HMI"] = (hmi["HMIS"], hmi["Recommendation"])

    # Sustainability
    sus = evaluate_sustainability(
        input("Track energy usage? (Yes, No): ").strip(),
        input("Use energy data to optimize? (No, Planned, Real-time): ").strip(),
        input("Estimate environmental impact? (Not considered, Basic, Modeled): ").strip()
    )
    module_scores["Sustainability"] = (sus["SUS"], sus["Recommendation"])

    # Communication
    coms = evaluate_communication(
        input("Communication protocol (Custom, ROS, OPC-UA, MQTT): ").strip(),
        input("Data sharing mode (Event, Streaming): ").strip()
    )
    module_scores["Communication"] = (coms["COMS"], coms["Recommendation"])

    # Data
    dms = evaluate_data_management(
        input("Data labeling method (Unstructured, Tagged, Fully Modeled): ").strip(),
        input("Data accessibility (Local only, Networked, Cloud): ").strip(),
        input("Closed-loop optimization (No, In planning, Yes): ").strip()
    )
    module_scores["Data"] = (dms["DMS"], dms["Recommendation"])

    # Generate report
    generate_dtda_pdf_report(module_scores)

if __name__ == "__main__":
    main()
