
# Digital Twin Disassembly Assistant - Evaluation Module

def evaluate_virtual_representation(tools, update_mode, sync_freq):
    tool_weights = {"CAD": 1.0, "Photogrammetry": 0.6, "LIDAR": 0.8}
    update_weights = {"Static": 0.4, "Event-triggered": 0.7, "Real-time": 1.0}
    sync_weights = {"Manual": 0.3, "Time-interval": 0.6, "Sensor-triggered": 1.0}
    modeling_score = sum(tool_weights.get(tool, 0) for tool in tools) / 3
    update_score = update_weights.get(update_mode, 0)
    sync_score = sync_weights.get(sync_freq, 0)
    DRS = modeling_score * 0.4 + update_score * 0.3 + sync_score * 0.3
    if DRS < 0.4:
        recommendation = "Basic modeling in use. Upgrade to CAD-based system with regular updates. Consider using LIDAR or photogrammetry for higher fidelity."
    elif 0.4 <= DRS < 0.7:
        recommendation = "Moderate DT setup. Add real-time or event-triggered updates to enhance responsiveness. Recommend basic simulation syncing."
    else:
        recommendation = "Strong virtual representation. Integrate with live feedback and ensure compatibility with DT simulation engines (e.g., RoboDK/Unity). Suggest cloud or edge-based architecture."
    return {"DRS": round(DRS, 2), "Recommendation": recommendation}

def evaluate_sequence_planning(sequence_source, sequence_reuse, automation_level):
    source_weights = {"Manual": 0.4, "CAD-based": 0.7, "AI-learned": 1.0}
    reuse_weights = {"Fixed": 0.3, "Semi-flexible": 0.6, "Dynamic": 1.0}
    automation_weights = {"Human-guided": 0.3, "Algorithmic": 1.0}
    SPS = source_weights.get(sequence_source, 0) * 0.4 + reuse_weights.get(sequence_reuse, 0) * 0.3 + automation_weights.get(automation_level, 0) * 0.3
    if SPS < 0.4:
        recommendation = "Your sequence planning is manual and rigid. Consider using CAD or AI-driven tools to generate adaptable sequences. Introduce automation gradually."
    elif 0.4 <= SPS < 0.7:
        recommendation = "Your setup supports some flexibility. To enhance adaptability, integrate AI for decision-making and allow dynamic reuse of disassembly patterns."
    else:
        recommendation = "Your sequence planning system is advanced and adaptable. Ensure it's integrated with the rest of your DT system for real-time updates and predictive control."
    return {"SPS": round(SPS, 2), "Recommendation": recommendation}

def evaluate_line_balancing(workflow_structure, task_allocation, idle_time_monitoring):
    workflow_weights = {"Linear": 0.5, "Parallel": 1.0}
    allocation_weights = {"Manual": 0.4, "Algorithm-based": 1.0}
    idle_weights = {"No": 0.2, "Occasionally": 0.6, "Continuously": 1.0}
    LBS = workflow_weights.get(workflow_structure, 0) * 0.3 + allocation_weights.get(task_allocation, 0) * 0.4 + idle_weights.get(idle_time_monitoring, 0) * 0.3
    if LBS < 0.4:
        recommendation = "Your line balancing approach is basic. Introduce algorithm-based task distribution and implement idle time tracking to optimize throughput."
    elif 0.4 <= LBS < 0.7:
        recommendation = "You have a moderately efficient line. To improve, enhance real-time monitoring of idle times and adopt parallel balancing where applicable."
    else:
        recommendation = "Your line balancing system is highly efficient. Maintain continuous optimization and consider predictive balancing for dynamic workloads."
    return {"LBS": round(LBS, 2), "Recommendation": recommendation}

def evaluate_monitoring_prediction(monitored_params, fault_prediction, data_logging):
    param_weights = {"Force": 0.2, "Vision": 0.2, "Speed": 0.2, "Torque": 0.2, "Temp": 0.2}
    fault_weights = {"None": 0.2, "Rule-based": 0.6, "ML": 1.0}
    logging_weights = {"Manual logs": 0.3, "CSV": 0.5, "Cloud": 0.8, "DBMS": 1.0}
    monitored_score = min(sum(param_weights.get(p, 0) for p in monitored_params), 1.0)
    MPS = monitored_score * 0.4 + fault_weights.get(fault_prediction, 0) * 0.3 + logging_weights.get(data_logging, 0) * 0.3
    if MPS < 0.4:
        recommendation = "Limited monitoring in place. Expand sensor coverage and adopt structured data logging. Begin with rule-based fault prediction."
    elif 0.4 <= MPS < 0.7:
        recommendation = "Your system has good monitoring coverage. Improve by transitioning to ML-based predictions and centralized cloud data handling."
    else:
        recommendation = "Your monitoring and prediction systems are robust. Explore real-time anomaly detection and integrate closed-loop feedback with DT logic."
    return {"MPS": round(MPS, 2), "Recommendation": recommendation}

def evaluate_visual_verification(confirmation_method, object_recognition_level, feedback_technologies):
    confirmation_weights = {"Human": 0.3, "Camera-based": 0.6, "AI-assisted": 1.0}
    recognition_weights = {"No": 0.2, "Partially": 0.6, "Fully": 1.0}
    tech_weights = {"OpenCV": 0.2, "YOLO": 0.3, "Depth Camera": 0.3, "LLM": 0.2}
    tech_score = min(sum(tech_weights.get(t, 0) for t in feedback_technologies), 1.0)
    VVS = confirmation_weights.get(confirmation_method, 0) * 0.3 + recognition_weights.get(object_recognition_level, 0) * 0.3 + tech_score * 0.4
    if VVS < 0.4:
        recommendation = "Minimal visual verification. Integrate camera-based checks and consider AI-assisted recognition using tools like YOLO or depth cameras."
    elif 0.4 <= VVS < 0.7:
        recommendation = "Moderate visual feedback in use. Improve reliability by combining multiple tools and enabling full object recognition."
    else:
        recommendation = "Advanced visual verification achieved. Maintain redundancy in tech stack and explore LLM-based validation for adaptive decision support."
    return {"VVS": round(VVS, 2), "Recommendation": recommendation}

def evaluate_hmi(ui_presence, real_time_control, feedback_type):
    ui_weights = {"None": 0.2, "Basic UI": 0.6, "Interactive UI": 1.0}
    control_weights = {"No": 0.2, "Limited": 0.6, "Yes": 1.0}
    feedback_weights = {"Status-only": 0.3, "Warnings": 0.6, "Suggestions": 1.0}
    HMIS = ui_weights.get(ui_presence, 0) * 0.4 + control_weights.get(real_time_control, 0) * 0.3 + feedback_weights.get(feedback_type, 0) * 0.3
    if HMIS < 0.4:
        recommendation = "Minimal operator interface. Add a basic dashboard and enable real-time feedback. Focus on improving communication clarity."
    elif 0.4 <= HMIS < 0.7:
        recommendation = "You have a functional HMI. Improve real-time operator control and include proactive suggestions to enhance usability."
    else:
        recommendation = "Robust HMI in place. Ensure UX is user-centered and add adaptive interfaces that evolve with operator preferences."
    return {"HMIS": round(HMIS, 2), "Recommendation": recommendation}

def evaluate_sustainability(energy_tracking, sequence_optimization, impact_estimation):
    energy_weights = {"No": 0.2, "Yes": 1.0}
    optimization_weights = {"No": 0.2, "Planned": 0.6, "Real-time": 1.0}
    impact_weights = {"Not considered": 0.2, "Basic": 0.6, "Modeled": 1.0}
    SUS = energy_weights.get(energy_tracking, 0) * 0.3 + optimization_weights.get(sequence_optimization, 0) * 0.4 + impact_weights.get(impact_estimation, 0) * 0.3
    if SUS < 0.4:
        recommendation = "Limited sustainability integration. Begin tracking energy usage and estimating impact to support eco-efficiency goals."
    elif 0.4 <= SUS < 0.7:
        recommendation = "Moderate sustainability awareness. Adopt real-time energy optimization and refine impact assessment methods."
    else:
        recommendation = "Strong sustainability practices in place. Expand predictive modeling and use metrics to drive eco-design and circular economy alignment."
    return {"SUS": round(SUS, 2), "Recommendation": recommendation}

def evaluate_communication(protocol_type, data_mode):
    protocol_weights = {"Custom": 0.4, "ROS": 0.6, "OPC-UA": 0.8, "MQTT": 1.0}
    data_mode_weights = {"Event": 0.6, "Streaming": 1.0}
    COMS = protocol_weights.get(protocol_type, 0) * 0.5 + data_mode_weights.get(data_mode, 0) * 0.5
    if COMS < 0.4:
        recommendation = "Custom communication detected. Consider using standard protocols like ROS or MQTT for better integration and scalability."
    elif 0.4 <= COMS < 0.7:
        recommendation = "Decent communication strategy. Enhance system resilience and real-time capability by upgrading to streaming modes and robust protocols like MQTT."
    else:
        recommendation = "Advanced communication infrastructure. Maintain scalability and ensure secure, low-latency performance for synchronized digital twin operation."
    return {"COMS": round(COMS, 2), "Recommendation": recommendation}

def evaluate_data_management(labeling_method, data_accessibility, closed_loop_use):
    labeling_weights = {"Unstructured": 0.3, "Tagged": 0.6, "Fully Modeled": 1.0}
    access_weights = {"Local only": 0.3, "Networked": 0.6, "Cloud": 1.0}
    loop_weights = {"No": 0.2, "In planning": 0.6, "Yes": 1.0}
    DMS = labeling_weights.get(labeling_method, 0) * 0.3 + access_weights.get(data_accessibility, 0) * 0.3 + loop_weights.get(closed_loop_use, 0) * 0.4
    if DMS < 0.4:
        recommendation = "Data handling is basic. Begin structuring and tagging data. Improve accessibility and aim for closed-loop feedback integration."
    elif 0.4 <= DMS < 0.7:
        recommendation = "Good data foundation. Next steps: move to full modeling, cloud access, and leverage data for adaptive process control."
    else:
        recommendation = "Excellent data strategy. Ensure high-frequency feedback loops are stable and continuously enhance your predictive control systems."
    return {"DMS": round(DMS, 2), "Recommendation": recommendation}
