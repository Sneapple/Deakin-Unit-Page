# AI-ML Feature Engineering Pipeline (AI004)

## Overview
This document describes the engineered features generated in the AI004 Feature Engineering pipeline. The pipeline processes raw event, cyber, and geo-temporal datasets to generate structured ML-ready features.



# 1. Hazard Features
These features capture disaster severity and event intensity.

- disaster_severity_score → weighted severity metric
- event_intensity_index → severity × duration
- hazard_normalized → normalized severity scale
- severity_change_rate → change over time
- hazard_trend_index → rolling mean severity
- severity_volatility → rolling std deviation
- multi_event_overlap_flag → high severity indicator


# 2. Cyber Features
These features represent cyber activity and attack behavior.

- cyber_incident_count → raw incident count
- cyber_intensity_score → normalized cyber activity
- scam_spike_rate → sudden change in incidents
- cyber_attack_frequency → rolling event count
- cyber_growth_rate → percentage change
- cyber_volatility → instability of cyber events
- incident_peak_flag → above-average activity flag


# 3. Temporal Features
Time-based behavioral features.

- rolling_cyber_mean → moving average of incidents
- time_since_last_event → time gap between events
- ema → exponential moving average
- lag_1 → previous timestep value
- lag_2 → 2-step lag
- time_decay_factor → exponential decay weighting



# 4. Geo Features
Location-based risk modeling.

- geo_risk_zone_score → risk scoring by severity
- location_encoded → categorical encoding of region
- regional_event_count → event density per location



# 5. Risk Features
Combined risk indicators.

- combined_risk_index → severity × cyber incidents
- adaptive_risk_index → normalized risk signal



# 6. Anomaly Features
Outlier detection signals.

- z_score → statistical deviation
- outlier_flag → anomaly detection flag


# Summary
This pipeline converts raw multi-domain data into structured ML-ready features suitable for:
- risk prediction
- anomaly detection
- cyber-hazard correlation modeling