"""PRJ-001 suite: task families with deterministic verifiers (verifier side, K2)."""
from suite.families import (f1_building_retrofit, f2_iot_diagnosis, f3_ev_charging, f4_robot_path,
                            f5_sdg_indicators, f6_quantum_dot, f7_iot_payback, f8_agent_pipeline)

FAMILIES = [f1_building_retrofit, f2_iot_diagnosis, f3_ev_charging, f4_robot_path,
            f5_sdg_indicators, f6_quantum_dot, f7_iot_payback, f8_agent_pipeline]
BY_ID = {f.FAMILY: f for f in FAMILIES}
