import functools
import random

from utils.written import as_written

from topics.dynamics.speed_distance_time   import generate_sdt
from topics.dynamics.acceleration          import generate_acceleration
from topics.dynamics.acceleration_s3       import (
    gen_initial_final_speed,
    generate_acceleration_basic,
)
from topics.dynamics.acceleration_n5       import (
    generate_acceleration_equation,
    generate_trolley_light_gates,
    generate_trolley_explain,
)
from topics.dynamics.instantaneous_speed_s3 import gen_instantaneous_speed, gen_average_speed_light_gate
from topics.dynamics.vt_graph_distance_s3   import (
    gen_vt_distance_simple,
    gen_vt_distance_trapezium,
    gen_vt_distance_compound,
)
from topics.dynamics.vt_graph_acceleration_s3 import (
    gen_accel_graph_compare,
    gen_accel_graph_basic,
    gen_accel_graph_compound,
)
from topics.dynamics.weight_calculations_s3 import generate_weight_calculations
from topics.dynamics.unbalanced_forces_s3   import (
    gen_horizontal_unbalanced_force,
    generate_unbalanced_forces_s3,
    gen_unknown_force,
    gen_fma,
    gen_slowing_down,
    gen_unknown_vertical_force,
    gen_skydiver_calculation,
    gen_explain_motion,
)
from topics.dynamics.forces                import (
    generate_forces,
    gen_compare_forces,
    gen_resultant_force,
    gen_horizontal_forces,
)
from topics.dynamics.vertical_forces       import (
    gen_vertical_forces,
    gen_freefall_acceleration,
    gen_parachute_deceleration,
)
from topics.dynamics.weight                import generate_weight
from topics.dynamics.energy                import (
    generate_energy,
    generate_energy_gpe,
    generate_energy_ke,
    generate_energy_work,
    generate_energy_conservation,
    gen_energy_explain,
)
from topics.dynamics.energy_power          import generate_power_basic, generate_power_exam
from topics.dynamics.projectiles           import (
    generate_projectiles,
    gen_free_fall_velocity_and_height,
    gen_free_fall_time,
    gen_projectile_time_explain,
)
from topics.dynamics.displacement          import (
    generate_vectors,
    generate_displacement_l1,
    generate_displacement_l2,
    generate_displacement_l3,
    gen_speed_velocity_from_displacement,
    generate_resultant_velocity,
)
from topics.dynamics.velocity_time_graphs  import (
    gen_which_graph_matches,
    gen_distance_displacement,
    gen_acceleration_interval,
    gen_describe_graph_stage,
)
from topics.dynamics.vectors_scalars       import gen_identify, gen_pairs
from topics.dynamics.definitions_n5        import (
    gen_term_to_definition,
    gen_definition_to_term,
    gen_statements,
)
from topics.dynamics.definitions_higher    import (
    PART1_GENERATORS as odu_part1_definitions,
    PART2_GENERATORS as odu_part2_definitions,
)
from topics.dynamics.equations_of_motion   import generate_equations_of_motion
from topics.dynamics.equations_of_motion_vertical import generate_equations_of_motion_vertical
from topics.dynamics.graphs_of_motion      import generate_graphs_of_motion, generate_at_graph_velocity
from topics.dynamics.special_relativity    import (
    generate_special_relativity,
    generate_relativity_velocity,
    generate_relativity_time_dilation,
    generate_relativity_length_contraction,
    generate_relativity_definitions,
)
from topics.dynamics.gravitation           import generate_orbital_gravitation
from topics.dynamics.expanding_universe_higher import (
    gen_eu_doppler,
    gen_eu_doppler_explain,
    gen_eu_redshift,
    gen_eu_hubble,
    gen_eu_evidence,
    gen_eu_stellar,
)
from topics.dynamics.newtons_law_gravitation_higher import (
    gen_grav_force_mass_distance,
    gen_grav_units_centre_distance,
    gen_grav_field_at_height,
    gen_grav_force_change,
)
from topics.dynamics.projectile_higher     import (
    generate_projectile_vertical_displacement,
    generate_projectile_vertical_time_from_top,
    generate_projectile_horizontal,
    generate_projectile_exam_mixed,
    generate_projectile_explain,
)
from topics.dynamics.towing                import (
    gen_l1_one_trailer_no_friction,
    gen_l2_one_trailer_friction,
    gen_l3_multi_trailer_no_friction,
    gen_l4_multi_trailer_friction,
    gen_exam_style as gen_towing_exam_style,
)
from topics.dynamics.resolving_forces_higher import (
    gen_rf_l1_components,
    gen_rf_l2_balancing_and_accel,
    gen_rf_l3_weight_on_slope,
    gen_rf_l4_slope_dynamics,
    gen_rf_l5_up_slope,
    gen_rf_l6_explain_angle,
)
from topics.dynamics.momentum_impulse      import (
    generate_momentum_basic,
    gen_stick_together,
    gen_separate,
    gen_explosion,
    generate_impulse_basic,
    gen_impulse_graph,
    gen_elastic_inelastic,
    gen_ke_lost,
    gen_impulse_explain,
)
from topics.dynamics.energy_work_power_higher import (
    generate_work_done as generate_work_done_higher,
    generate_power as generate_power_higher,
    gen_energy_ep_ek,
    gen_energy_friction_force,
    gen_conservation_power,
)
from topics.dynamics.effective_weight_higher import (
    generate_effective_weight_lifts,
    generate_effective_weight_beyond_lifts,
    gen_ew_explain_freefall,
)

from topics.electricity.current          import generate_current
from topics.electricity.ohms_law         import generate_ohms_law
from topics.electricity.resistors        import generate_resistors, generate_series, generate_parallel, generate_complex
from topics.electricity.power            import generate_power
from topics.electricity.potential_divider import generate_potential_divider
from topics.electricity.circuits         import generate_circuits
from topics.dynamics.definitions_s3 import MOTION_GENERATORS as s3_motion_definitions, FORCES_GENERATORS as s3_forces_definitions
from topics.waves.definitions_s3 import GENERATORS as s3_waves_definitions
from topics.electricity_and_energy.definitions_n4 import GENERATORS as n4_electricity_definitions
from topics.waves.definitions_n4 import GENERATORS as n4_waves_definitions
from topics.dynamics.definitions_n4 import GENERATORS as n4_dynamics_definitions
from topics.skills.definitions_n5 import GENERATORS as skills_n5_definitions
from topics.dynamics.definitions_higher import CRASH_GENERATORS as crash_odu_definitions
from topics.properties.properties_exam_n5 import (
    gen_pm_heat_then_boil, gen_pm_latent_power, gen_pm_heating_curve,
    gen_pm_gas_kelvin, gen_pm_pressure_weight, gen_pm_kinetic_model, gen_pm_gas_experiments,
)
from topics.particles_and_waves.particles_waves_higher import (
    gen_pw_charged_speed, gen_pw_accelerators, gen_pw_magnetic, gen_pw_wire, gen_pw_magnets, gen_pw_linac, gen_pw_hadron_charge, gen_pw_bosons,
    gen_pw_mass_energy, gen_pw_reactions_per_second, gen_pw_nuclear_equations, gen_pw_fission_fusion, gen_pw_isl, gen_pw_irradiance,
    gen_pw_photoelectric, gen_pw_pe_effects, gen_pw_pe_graph, gen_pw_grating, gen_pw_path_difference,
    gen_pw_energy_levels, gen_pw_spectra_explain, gen_pw_refraction, gen_pw_refraction_explain,
)
from topics.particles_and_waves.interference_prereq_higher import (
    gen_ip_wave_speed, gen_ip_units, gen_ip_meeting,
)
from topics.electricity.electricity_exam_n5 import (
    gen_ec_charge, gen_ec_electrons, gen_ec_ac_dc,
    gen_ec_ew_qv, gen_ec_gradient, gen_ec_voltage_meaning,
    gen_ec_series_parallel, gen_ec_parallel_total_current, gen_ec_circuit_changes, gen_ec_three_resistors,
    gen_ec_led_resistor, gen_ec_divider_switch, gen_ec_transistor_explain, gen_ec_transistor_explain_top, gen_ec_transistor_explain_bottom, gen_ec_sensor_voltage,
    gen_ec_fuse, gen_ec_power_i2r, gen_ec_energy_time, gen_ec_toaster_statements,
    gen_ec_parallel_compare, gen_ec_series_current, gen_ec_switch_ammeter, gen_ec_ohm_experiment, gen_ec_non_ohmic, gen_ec_current_then_voltage, gen_ec_wire_compare, gen_ec_wire_explain,
)
from topics.electricity.electricity_higher import (
    gen_he_peak_rms, gen_he_scope, gen_he_ac_explain,
    gen_he_resistance_power, gen_he_divider, gen_he_circuit_explain,
    gen_he_emf_calc, gen_he_emf_graph, gen_he_emf_explain,
    gen_he_cap_charge, gen_he_cap_energy, gen_he_cap_curves,
    gen_he_led_photon, gen_he_band_explain,
)
from topics.electricity.definitions_n5  import GENERATORS as electricity_n5_definitions
from topics.electricity.definitions_higher import GENERATORS as electricity_higher_definitions

from topics.radiation.dose               import generate_dose
from topics.radiation.half_life          import generate_half_life
from topics.radiation.activity           import generate_activity
from topics.radiation.definitions_n5     import GENERATORS as radiation_n5_definitions
from topics.radiation.radiation_exam_n5  import (
    gen_rd_dose, gen_rd_nature, gen_hl_activity, gen_hl_fission_power, gen_hl_explain,
)
from topics.space.space_n5               import (
    gen_sp_weight, gen_sp_rocket, gen_sp_explain, gen_cs_lightyear, gen_cs_light_time, gen_cs_explain,
)
from topics.space.definitions_n5         import GENERATORS as space_n5_definitions

from topics.waves.wave_speed             import generate_wave_speed
from topics.waves.period_frequency       import generate_period_frequency
from topics.waves.combined               import generate_waves_combined
import topics.waves.waves_s3 as s3w
from topics.waves.definitions_n5         import GENERATORS as waves_n5_definitions
from topics.waves.waves_exam_n5          import (
    gen_wv_echo, gen_wv_parameters, gen_wv_behaviour, gen_em_calc, gen_em_bands, gen_rf_explain, gen_rf_calc,
)

from topics.properties.pressure          import generate_pressure
from topics.properties.gas_laws          import generate_gas_laws
from topics.properties.heat              import (
    generate_heat, generate_heat_shc, generate_heat_latent,
    generate_heat_exam_icemachine,
)
from topics.properties.definitions_n5    import GENERATORS as properties_n5_definitions

from topics.particles_and_waves.standard_model import (
    generate_standard_model_classification,
    generate_standard_model_order_of_magnitude,
)
from topics.particles_and_waves.definitions_higher import (
    PARTICLES_GENERATORS as particles_definitions,
    WAVES_GENERATORS as waves_definitions,
)

from topics.electricity_and_energy.electrical_power import generate_electrical_power
from topics.electricity_and_energy.efficiency       import (
    generate_efficiency,
    generate_power_efficiency_scenario,
)
from topics.electricity_and_energy.knowledge        import (
    generate_renewable_energy,
    generate_input_output_devices,
    generate_electromagnets,
)

from topics.exam_style.base import EXAM_STYLE
from core.engine.units import unit_entries
from utils.diagrams import with_diagram
from utils.ah_hints import with_hints
from utils.light_gate_diagram import light_gate_diagram
from topics.exam_style import (
    n5_dynamics, n5_electricity, n5_radiation, n5_waves, n5_properties, n5_space,
    higher_odu, higher_particles_waves, higher_electricity, higher_topic_exams,
    higher_topic_exams_odu, higher_topic_exams_electricity,
)

from topics.skills.rearranging import GENERATORS as rearranging
from topics.skills import proportional as skills_proportional
from topics.skills.prefixes import (
    gen_name_to_power,
    gen_power_to_name,
    gen_symbol_to_name,
    gen_name_to_symbol,
)

from topics.rotational_motion import (
    angular_motion_ah as ah_ang,
    astrophysics_ah as ah_astro,
    gravitation_ah as ah_grav,
    kinematics_ah as ah_kin,
    rotational_dynamics_ah as ah_rot,
)
from topics.rotational_motion.definitions_ah import rotational_motion_ah_definitions
from topics.exam_style import ah_rotational_astro
from topics.quanta_waves import (
    interference_ah as ah_int,
    polarisation_ah as ah_pol,
    quantum_ah as ah_quant,
    shm_ah as ah_shm,
    space_particles_ah as ah_space,
    waves_ah as ah_waves,
)
from topics.quanta_waves.definitions_ah import quanta_waves_ah_definitions
from topics.exam_style import ah_quanta_waves, ah_topic_exams

QUAL_REGISTRY = {
    "S3": {
        "Dynamics Part 1 (Motion)": {
            "Speed, Distance & Time": generate_sdt,
            "Acceleration": {
                "Acceleration, Time & Change in Speed": generate_acceleration_basic,
                "Initial & Final Speed":                gen_initial_final_speed,
            },
            "Instantaneous Speed": {
                "Instantaneous Speed at a Point": gen_instantaneous_speed,
                "Average Speed Over the Run":     gen_average_speed_light_gate,
            },
            "V-T Graphs": {
                "Distance — Simple Shapes":    gen_vt_distance_simple,
                "Distance — Trapezium Shapes": gen_vt_distance_trapezium,
                "Distance — Compound Graphs":  gen_vt_distance_compound,
                "Acceleration — Comparing Steepness":   gen_accel_graph_compare,
                "Acceleration — Calculating from a Graph": gen_accel_graph_basic,
                "Acceleration — Compound Graphs":       gen_accel_graph_compound,
            },
            "Definitions": s3_motion_definitions,
        },
        "Dynamics Part 2 (Forces)": {
            "Weight Calculations": generate_weight_calculations,
            "Unbalanced Forces": {
                "Horizontal (driving vs friction)": gen_horizontal_unbalanced_force,
                "Vertical (with weight)":           generate_unbalanced_forces_s3,
                "Unknown Force (friction or driving)": gen_unknown_force,
                "F = ma":                           gen_fma,
                "Slowing Down":                     gen_slowing_down,
                "Unknown Vertical Force":           gen_unknown_vertical_force,
                "Skydiver Calculations":            gen_skydiver_calculation,
                "Explain Motion":                   gen_explain_motion,
            },
            "Definitions": s3_forces_definitions,
        },
        "Waves": {
            "Wave Properties": {
                "Amplitude from Crest to Trough":    s3w.gen_amplitude_from_crest_to_trough,
                "Crest to Trough from Amplitude":    s3w.gen_crest_to_trough_from_amplitude,
                "Wavelength from Several Waves":     s3w.gen_wavelength_from_several_waves,
                "Units of Wave Quantities":          s3w.gen_unit_of_quantity,
                "Types and Features of Waves":       s3w.gen_wave_facts,
            },
            "Period & Frequency": {
                "Frequency from Number of Waves and Time": s3w.gen_find_frequency,
                "Number of Waves":                         s3w.gen_find_number_of_waves,
                "Time for a Number of Waves":              s3w.gen_find_time,
                "Period from Frequency":                   s3w.gen_find_period,
                "Frequency from Period":                   s3w.gen_find_frequency_from_period,
                "Period from Number of Waves and Time":    s3w.gen_period_from_count,
                "Number of Waves from Period":             s3w.gen_waves_in_time_from_period,
            },
            "Wave Speed": {
                "Speed from Distance and Time":      s3w.gen_speed_from_distance_time,
                "Distance from Speed and Time":      s3w.gen_distance_from_speed_time,
                "Time from Distance and Speed":      s3w.gen_time_from_distance_speed,
                "Speed from Frequency and Wavelength": s3w.gen_speed_from_f_lambda,
                "Wavelength from Speed and Frequency": s3w.gen_wavelength_from_v_f,
                "Frequency from Speed and Wavelength": s3w.gen_frequency_from_v_lambda,
            },
            "Waves Combined": {
                "Speed from Number of Waves, Time and Wavelength": s3w.gen_speed_from_count_wavelength,
                "Speed from Period and Wavelength":                s3w.gen_speed_from_period_wavelength,
                "Wavelength from Number of Waves, Time and Speed": s3w.gen_wavelength_from_count_speed,
                "Wavelength from Distance, Time and Frequency":    s3w.gen_wavelength_from_distance_time_frequency,
                "New Wavelength When Frequency Changes":           s3w.gen_new_wavelength_when_frequency_changes,
            },
            "Echoes": {
                "Distance to the Reflecting Object":    s3w.gen_echo_distance,
                "Speed from an Echo":                   s3w.gen_echo_speed,
                "Time Before the Echo Returns":         s3w.gen_echo_time,
                "The Double Distance Idea":             s3w.gen_echo_concept,
            },
            "Diffraction": {
                "What Diffraction Is":                  s3w.gen_diffraction_meaning,
                "What Stays the Same":                  s3w.gen_diffraction_unchanged,
                "Waves After a Gap":                    s3w.gen_diffraction_after_gap,
                "Gap Size and Diffraction":             s3w.gen_diffraction_gap_size,
                "Wavelength and Diffraction":           s3w.gen_diffraction_wavelength_effect,
                "Explaining Diffraction":               s3w.gen_diffraction_explain,
                "Wavelength Then Gap Size":             s3w.gen_diffraction_gap_from_wavelength,
            },
            "Wave Graphs": {
                "Amplitude from a Graph":   s3w.gen_amplitude_from_graph,
                "Wavelength from a Graph":  s3w.gen_wavelength_from_graph,
                "Frequency from a Graph":   s3w.gen_frequency_from_graph,
                "Reading a Line Graph":     s3w.gen_read_line_graph,
            },
            "Definitions":        s3_waves_definitions,
        },
        "Skills": {
            "Rearranging Relationships": rearranging["S3"],
        },
    },
    "National 4": {
        "Electricity and Energy": {
            "Electrical Power":     generate_electrical_power,
            "Efficiency":           generate_efficiency,
            "Power and Efficiency": generate_power_efficiency_scenario,
            "Renewable Energy":     generate_renewable_energy,
            "Input/Output Devices": generate_input_output_devices,
            "Electromagnets":       generate_electromagnets,
            "Current":              generate_current,
            "Ohm's Law":            generate_ohms_law,
            "Definitions":          n4_electricity_definitions,
        },
        "Waves and Radiation": {
            "Wave Speed": generate_wave_speed,
            "Dose":       generate_dose,
            "Half-Life":  generate_half_life,
            "Activity":   generate_activity,
            "Definitions": n4_waves_definitions,
        },
        "Dynamics and Space": {
            "Speed, Distance & Time": generate_sdt,
            "Weight":                 generate_weight,
            "Acceleration":           generate_acceleration,
            "Pressure":               generate_pressure,
            "Definitions":            n4_dynamics_definitions,
        },
        "Skills": {
            "Rearranging Relationships": rearranging["N4"],
        },
    },
    "National 5": {
        "Dynamics": {
            "Speed, Distance & Time": generate_sdt,
            "Acceleration": {
                "Using a = (v − u) ÷ t":            generate_acceleration_equation,
                "Trolley on a Slope — Light Gates":  generate_trolley_light_gates,
                "Trolley on a Slope — Method":       generate_trolley_explain,
            },
            "Forces": {
                "Explain — Comparing Forces": gen_compare_forces,
                "Resultant Force at Right Angles": gen_resultant_force,
                "Horizontal Forces":     gen_horizontal_forces,
                "Vertical Forces":       gen_vertical_forces,
            },
            "Vertical Motion": {
                "Free-Fall Acceleration": gen_freefall_acceleration,
                "Parachute Deceleration": gen_parachute_deceleration,
            },
            "Weight":                 generate_weight,
            "Energy": {
                "Gravitational Potential Energy": generate_energy_gpe,
                "Kinetic Energy":                 generate_energy_ke,
                "Conservation of Energy":         generate_energy_conservation,
                "Work Done":                      generate_energy_work,
                "Power — Basic":                  generate_power_basic,
                "Power — Exam-style":             generate_power_exam,
                "Explain":                        gen_energy_explain,
            },
            "Projectile Motion": {
                "Vertical Motion — Velocity & Height Fallen": gen_free_fall_velocity_and_height,
                "Vertical Motion — Time to Fall": gen_free_fall_time,
                "Full Projectile Motion": generate_projectiles,
                "Explain — Time to Hit the Ground": gen_projectile_time_explain,
            },
            "Distance and Displacement": {
                "Level 1 — 1D":                     generate_displacement_l1,
                "Level 2 — Two Displacements (2D)":  generate_displacement_l2,
                "Level 3 — Multiple Displacements (2D)": generate_displacement_l3,
            },
            "Vectors and Scalars": {
                "Identify Scalar or Vector":  gen_identify,
                "Scalar & Vector Pairs":      gen_pairs,
            },
            "Definitions": {
                "Term → Definition":          gen_term_to_definition,
                "Definition → Term":          gen_definition_to_term,
                "Which Statements Are Correct?": gen_statements,
            },
            "Speed and Velocity": {
                "From a Compound Displacement": gen_speed_velocity_from_displacement,
                "Resultant Velocity": generate_resultant_velocity,
            },
            "Velocity-Time Graphs": {
                "Describe Motion from a Graph": gen_describe_graph_stage,
                "Which Graph Matches?": gen_which_graph_matches,
                "Distance and Displacement": gen_distance_displacement,
                "Acceleration from an Interval": gen_acceleration_interval,
            },
        },
        "Electricity": {
            "Current":            generate_current,
            "Ohm's Law":          generate_ohms_law,
            "Resistors": {
                "Series":   generate_series,
                "Parallel": generate_parallel,
                "Complex":  generate_complex,
            },
            "Electrical Power":   generate_power,
            "Potential Divider": {
                "1 — Potential Divider Calculations": generate_potential_divider,
                "2 — LED Series Resistor":            gen_ec_led_resistor,
            },
            "Circuits":           generate_circuits,
            "Charge Carriers": {
                "1 — Charge, Current and Time":      gen_ec_charge,
                "2 — Electrons and Sparks":           gen_ec_electrons,
                "3 — a.c., d.c. and Electric Fields": gen_ec_ac_dc,
            },
            "Potential Difference": {
                "1 — Energy and Charge (Ew = QV)":   gen_ec_ew_qv,
                "2 — Resistance from a V–I Gradient": gen_ec_gradient,
                "3 — What a Voltage Means":          gen_ec_voltage_meaning,
                "4 — Ohm's Law Experiments and Graphs": gen_ec_ohm_experiment,
                "5 — Non-ohmic Components":          gen_ec_non_ohmic,
            },
            "Circuit Rules": {
                "1 — Series–Parallel Current":       gen_ec_series_parallel,
                "2 — Identical Loads in Parallel":   gen_ec_parallel_total_current,
                "3 — Explain Circuit Changes":       gen_ec_circuit_changes,
                "4 — Three-Resistor Arrangements":   gen_ec_three_resistors,
                "5 — Which Branch? (Current and Voltage)": gen_ec_parallel_compare,
                "6 — Current in a Series Circuit":   gen_ec_series_current,
                "7 — Switches and the Ammeter":      gen_ec_switch_ammeter,
                "8 — Current First, Then Voltages":  gen_ec_current_then_voltage,
            },
            "Resistance of a Wire": {
                "1 — Comparing Wires":               gen_ec_wire_compare,
                "2 — Explaining Wire Resistance":    gen_ec_wire_explain,
            },
            "Transistor Switches": {
                "1 — Calculations: Sensor Voltage and Switching": gen_ec_divider_switch,
                "2 — Explanations: Voltage Changes (LURVD/TURVD)": gen_ec_sensor_voltage,
                "3 — Explanations: Sensor at the Bottom": gen_ec_transistor_explain_bottom,
                "4 — Explanations: Sensor at the Top":    gen_ec_transistor_explain_top,
            },
            "Power and Fuses": {
                "1 — Energy, Power and Time":        gen_ec_energy_time,
                "2 — Choosing a Fuse":               gen_ec_fuse,
                "3 — P = I²R and P = V²/R":          gen_ec_power_i2r,
                "4 — Power Statements":              gen_ec_toaster_statements,
            },
            "Definitions": electricity_n5_definitions,
        },
        "Radiation": {
            "Dose":      generate_dose,
            "Half-Life": generate_half_life,
            "Activity":  generate_activity,
            "Nuclear Radiation and Dosimetry": {
                "1 — Absorbed and Equivalent Dose":   gen_rd_dose,
                "2 — Radiation, Ionisation and Uses": gen_rd_nature,
            },
            "Half-Life, Fission and Fusion": {
                "1 — Activity and Half-Life":         gen_hl_activity,
                "2 — Power from Fission":             gen_hl_fission_power,
                "3 — Half-Life, Fission and Fusion Explained": gen_hl_explain,
            },
            "Definitions": radiation_n5_definitions,
        },
        "Waves": {
            "Wave Speed":        generate_wave_speed,
            "Period & Frequency": generate_period_frequency,
            "Waves Combined":    generate_waves_combined,
            "Wave Parameters and Behaviours": {
                "1 — Echoes":                         gen_wv_echo,
                "2 — Amplitude, Wavelength and Frequency": gen_wv_parameters,
                "3 — Describing Waves and Diffraction": gen_wv_behaviour,
            },
            "Electromagnetic Spectrum": {
                "1 — Calculations (v = fλ, d = vt)":  gen_em_calc,
                "2 — Bands, Detectors and Uses":      gen_em_bands,
            },
            "Refraction of Light": {
                "1 — Explaining Refraction":          gen_rf_explain,
                "2 — Wavelength in a Medium":         gen_rf_calc,
            },
            "Definitions":       waves_n5_definitions,
        },
        "Space": {
            "Space Exploration": {
                "1 — Weight on Other Planets":        gen_sp_weight,
                "2 — Rocket Launch (F = ma)":         gen_sp_rocket,
                "3 — Satellites and Space Travel":    gen_sp_explain,
            },
            "Cosmology": {
                "1 — Light-Years":                    gen_cs_lightyear,
                "2 — Light Travel Time":              gen_cs_light_time,
                "3 — Big Bang, Telescopes and Spectra": gen_cs_explain,
            },
            "Definitions": space_n5_definitions,
        },
        "Properties": {
            "Pressure": {
                "p = F/A":                        generate_pressure,
                "Weight and Total Contact Area":  gen_pm_pressure_weight,
            },
            "Gas Laws": {
                "Gas Law Calculations":           generate_gas_laws,
                "Kelvin and the Combined Gas Law": gen_pm_gas_kelvin,
                "Kinetic Model and Kelvin":       gen_pm_kinetic_model,
                "Gas Law Experiments":            gen_pm_gas_experiments,
            },
            "Heat": {
                "Specific Heat Capacity": generate_heat_shc,
                "Specific Latent Heat":   generate_heat_latent,
                "Mixed":                  generate_heat,
                "Ice Machine (multi-step)": generate_heat_exam_icemachine,
                "Heating Then Boiling":   gen_pm_heat_then_boil,
                "Latent Heat with Power": gen_pm_latent_power,
                "Heating Curves and Heat Loss": gen_pm_heating_curve,
            },
            "Definitions": properties_n5_definitions,
        },
        "Skills": {
            "Scientific Prefixes": {
                "Name → Power of 10": gen_name_to_power,
                "Power of 10 → Name": gen_power_to_name,
                "Symbol → Name":      gen_symbol_to_name,
                "Name → Symbol":      gen_name_to_symbol,
            },
            "Rearranging Relationships": rearranging["N5"],
            "Proportional Thinking": skills_proportional.GENERATORS,
            "Definitions": skills_n5_definitions,
        },
    },
    "Higher": {
        "Our Dynamic Universe (Part 1)": {
            "Equations of Motion": {
                "Horizontal Motion": generate_equations_of_motion,
                "Vertical Motion":   generate_equations_of_motion_vertical,
            },
            "Graphs of Motion": {
                "Graph Matching":          generate_graphs_of_motion,
                "Velocity from a-t Graph": generate_at_graph_velocity,
            },
            "Towing": {
                "Level 1 — One Trailer, No Friction":        gen_l1_one_trailer_no_friction,
                "Level 2 — One Trailer, With Friction":      gen_l2_one_trailer_friction,
                "Level 3 — Multiple Trailers, No Friction":  gen_l3_multi_trailer_no_friction,
                "Level 4 — Multiple Trailers, With Friction": gen_l4_multi_trailer_friction,
                "Level 5 — Exam Style":                      gen_towing_exam_style,
            },
            "Components of Vectors": {
                "Level 1 — Finding Components":                              gen_rf_l1_components,
                "Level 2 — Balancing Forces and Force from Acceleration":    gen_rf_l2_balancing_and_accel,
                "Level 3 — Weight on a Slope":                               gen_rf_l3_weight_on_slope,
                "Level 4 — Acceleration, Force and Angle on a Slope":        gen_rf_l4_slope_dynamics,
                "Level 5 — Sliding Up a Slope With Friction":                gen_rf_l5_up_slope,
                "Level 6 — Explain: Effect of Angle":                        gen_rf_l6_explain_angle,
            },
            "Momentum and Impulse": {
                "Momentum":                    generate_momentum_basic,
                "Collisions — Stick Together":  gen_stick_together,
                "Collisions — Separate":        gen_separate,
                "Explosions and Recoil":        gen_explosion,
                "Impulse":                      generate_impulse_basic,
                "Impulse from a Force-Time Graph": gen_impulse_graph,
                "Elastic and Inelastic Collisions": gen_elastic_inelastic,
                "Kinetic Energy Lost — Collisions": gen_ke_lost,
                "Explain — Reducing Injury":    gen_impulse_explain,
            },
            "Energy, Work and Power": {
                "Work Done":                   generate_work_done_higher,
                "Power":                        generate_power_higher,
                "Conservation — Ep and Ek":     gen_energy_ep_ek,
                "Conservation — Frictional Force": gen_energy_friction_force,
                "Conservation — Power":  gen_conservation_power,
            },
            "Effective Weight": {
                "Lifts":                         generate_effective_weight_lifts,
                "Beyond Lifts":                   generate_effective_weight_beyond_lifts,
                "Beyond Lifts — Explain Free Fall": gen_ew_explain_freefall,
            },
            "Definitions": odu_part1_definitions,
        },
        "Our Dynamic Universe (Part 2)": {
            "Projectile Motion": {
                "1 — Vertical Motion: Displacement and Height": generate_projectile_vertical_displacement,
                "2 — Vertical Motion: Time from Highest Point":  generate_projectile_vertical_time_from_top,
                "3 — Horizontal Motion":                         generate_projectile_horizontal,
                "4 — Exam Style (Mixed)":                        generate_projectile_exam_mixed,
                "5 — Explain":                                   generate_projectile_explain,
            },
            "Gravitation": {
                "1 — Force, Mass or Distance":              gen_grav_force_mass_distance,
                "2 — Units and Centre-to-Centre Distance":  gen_grav_units_centre_distance,
                "3 — g at a Height":                        gen_grav_field_at_height,
                "4 — How Does the Force Change?":           gen_grav_force_change,
            },
            "Special Relativity": {
                "Newtonian Relative Velocity": generate_relativity_velocity,
                "Time Dilation":               generate_relativity_time_dilation,
                "Length Contraction":          generate_relativity_length_contraction,
                "Definitions and Explain":     generate_relativity_definitions,
            },
            "The Expanding Universe": {
                "1 — Doppler Effect Calculations":           gen_eu_doppler,
                "2 — Explaining the Doppler Effect":         gen_eu_doppler_explain,
                "3 — Redshift and Recessional Velocity":     gen_eu_redshift,
                "4 — Hubble's Law and the Age of the Universe": gen_eu_hubble,
                "5 — Evidence, Dark Matter and Dark Energy": gen_eu_evidence,
                "6 — Stellar Temperature":                   gen_eu_stellar,
            },
            "Definitions": odu_part2_definitions,
        },
        "Particles": {
            "Forces on Charged Particles": {
                "1 — Speed After Acceleration (W = QV)": gen_pw_charged_speed,
                "2 — Fields and Accelerators":           gen_pw_accelerators,
                "3 — Force in a Magnetic Field":         gen_pw_magnetic,
                "4 — Linear Accelerator Calculations":   gen_pw_linac,
                "5 — Magnetic Field Around a Wire":      gen_pw_wire,
                "6 — Magnetic Field Patterns":           gen_pw_magnets,
            },
            "Standard Model": {
                "Particle Classification": generate_standard_model_classification,
                "Order of Magnitude":     generate_standard_model_order_of_magnitude,
                "Hadron Charges":         gen_pw_hadron_charge,
                "Forces, Bosons and Definitions": gen_pw_bosons,
            },
            "Nuclear Reactions": {
                "Nuclear Equations":               gen_pw_nuclear_equations,
                "Fission and Fusion":              gen_pw_fission_fusion,
                "1 — Energy Released (E = mc²)":   gen_pw_mass_energy,
                "2 — Reactions per Second":        gen_pw_reactions_per_second,
            },
            "Definitions": particles_definitions,
        },
        "Waves": {
            "Inverse Square Law": {
                "1 — Irradiance at a New Distance": gen_pw_isl,
                "2 — Irradiance, I = P/A":          gen_pw_irradiance,
            },
            "The Photoelectric Effect": {
                "1 — Ek and Speed of Photoelectrons": gen_pw_photoelectric,
                "2 — Irradiance, Frequency and Definitions": gen_pw_pe_effects,
                "3 — Graph of Ek against Frequency": gen_pw_pe_graph,
            },
            "Interference Prerequisites": {
                "1 — Wave Speed and Period":        gen_ip_wave_speed,
                "2 — Units of Wavelength":          gen_ip_units,
                "3 — Waves Meeting and Diffraction": gen_ip_meeting,
            },
            "Interference": {
                "1 — Path Difference":              gen_pw_path_difference,
                "2 — Diffraction Gratings":         gen_pw_grating,
            },
            "Spectra": {
                "1 — Energy Levels (E₂ − E₁ = hf)": gen_pw_energy_levels,
                "2 — Explaining Spectra":           gen_pw_spectra_explain,
            },
            "Refraction of Light": {
                "1 — Refractive Index, Speed and Critical Angle": gen_pw_refraction,
                "2 — Explaining Refraction":        gen_pw_refraction_explain,
            },
            "Definitions": waves_definitions,
        },
        "Electricity": {
            "Monitoring and Measuring AC": {
                "1 — Peak and r.m.s. Values":       gen_he_peak_rms,
                "2 — Oscilloscope Traces":          gen_he_scope,
                "3 — Explaining AC":                gen_he_ac_explain,
            },
            "Current, Potential Difference, Power and Resistance": {
                "1 — Resistor Networks and Power":  gen_he_resistance_power,
                "2 — Potential Dividers":           gen_he_divider,
                "3 — Explaining Circuit Changes":   gen_he_circuit_explain,
            },
            "Electrical Sources and Internal Resistance": {
                "1 — E = V + Ir":                   gen_he_emf_calc,
                "2 — V–I Graphs":                   gen_he_emf_graph,
                "3 — e.m.f. and t.p.d. Explained":  gen_he_emf_explain,
            },
            "Capacitors": {
                "1 — Charge and Capacitance":       gen_he_cap_charge,
                "2 — Energy Stored":                gen_he_cap_energy,
                "3 — Charging and Discharging":     gen_he_cap_curves,
            },
            "Semiconductors and p-n Junctions": {
                "1 — LED Photons and Band Gaps":    gen_he_led_photon,
                "2 — Band Theory":                  gen_he_band_explain,
            },
            "Definitions": electricity_higher_definitions,
        },
        "Skills": {
            "Rearranging Relationships": rearranging["Higher"],
            "Proportional Thinking": skills_proportional.GENERATORS,
            "Inverse Square Laws": skills_proportional.INVERSE_SQUARE,
        },
    },
    "Crash Higher": {
        "Our Dynamic Universe": {
            "Speed, Distance & Time": generate_sdt,
            "Acceleration":           generate_acceleration,
            "Forces":                 generate_forces,
            "Weight":                 generate_weight,
            "Energy":                 generate_energy,
            "Projectile Motion":      generate_projectiles,
            "Vectors":                generate_vectors,
            "Definitions":            crash_odu_definitions,
        },
        "Particles": {
            "Energy":             generate_energy,
            "Standard Model": {
                "Particle Classification": generate_standard_model_classification,
                "Order of Magnitude":     generate_standard_model_order_of_magnitude,
            },
            "Definitions": particles_definitions,
        },
        "Waves": {
            "Wave Speed":         generate_wave_speed,
            "Period & Frequency": generate_period_frequency,
            "Waves Combined":     generate_waves_combined,
            "Definitions": waves_definitions,
        },
        "Electricity": {
            "Current":           generate_current,
            "Ohm's Law":         generate_ohms_law,
            "Resistors":         generate_resistors,
            "Electrical Power":  generate_power,
            "Potential Divider": generate_potential_divider,
            "Circuits":          generate_circuits,
            "Definitions":       electricity_higher_definitions,
        },
    },
    "Advanced Higher": {
        "Rotational Motion and Astrophysics": {
            "Kinematic Relationships": {
                "1 — Differentiating for v and a":      ah_kin.gen_differentiate,
                "2 — Integrating from a(t)":            ah_kin.gen_integrate,
                "3 — Gradients and Areas of Graphs":    ah_kin.gen_graphs,
            },
            "Angular Motion": {
                "1 — Radians and Angular Velocity":     ah_ang.gen_radians_speed,
                "2 — Angular Equations of Motion":      ah_ang.gen_angular_equations,
                "3 — Angular and Tangential Motion":    ah_ang.gen_tangential,
            },
            "Centripetal Force": {
                "1 — Centripetal Force and Acceleration": ah_ang.gen_centripetal_calc,
                "2 — Vertical Circles":                   ah_ang.gen_vertical_circle,
                "3 — Explain":                            ah_ang.gen_centripetal_explain,
            },
            "Rotational Dynamics": {
                "1 — Moment of Inertia":                ah_rot.gen_moment_of_inertia,
                "2 — Torque and Angular Acceleration":  ah_rot.gen_torque,
                "3 — Angular Momentum":                 ah_rot.gen_angular_momentum,
                "4 — Rotational Kinetic Energy":        ah_rot.gen_rotational_energy,
                "5 — Explain":                          ah_rot.gen_rotation_explain,
            },
            "Gravitation": {
                "1 — Satellites and Orbits":                 ah_grav.gen_satellites,
                "2 — Gravitational Potential and Energy":    ah_grav.gen_potential_energy,
                "3 — Escape Velocity":                       ah_grav.gen_escape_velocity,
                "4 — Explain":                               ah_grav.gen_gravitation_explain,
            },
            "General Relativity": {
                "1 — Schwarzschild Radius":             ah_astro.gen_schwarzschild,
                "2 — Explaining General Relativity":    ah_astro.gen_relativity_explain,
            },
            "Stellar Physics": {
                "1 — Apparent Brightness and Distance":  ah_astro.gen_brightness,
                "2 — Luminosity, Radius and Temperature": ah_astro.gen_luminosity,
                "3 — Stellar Evolution and the H–R Diagram": ah_astro.gen_stellar_explain,
            },
            "Definitions": rotational_motion_ah_definitions,
        },
        "Quanta and Waves": {
            "Introduction to Quantum Theory": {
                "1 — Photon Energy (E = hf)":           ah_quant.gen_photon_energy,
                "2 — The Bohr Model":                   ah_quant.gen_bohr,
                "3 — de Broglie Wavelength":            ah_quant.gen_de_broglie,
                "4 — Uncertainty Principle":            ah_quant.gen_uncertainty,
                "5 — Explain":                          ah_quant.gen_quantum_explain,
            },
            "Particles from Space": {
                "1 — Charged Particles in Magnetic Fields": ah_space.gen_circular_path,
                "2 — Helical Paths":                        ah_space.gen_helical_path,
                "3 — Explain":                              ah_space.gen_particles_explain,
            },
            "Simple Harmonic Motion": {
                "1 — Displacement, Acceleration and Frequency": ah_shm.gen_shm_motion,
                "2 — Velocity and Energy":                      ah_shm.gen_shm_energy,
                "3 — Mass on a Spring":                         ah_shm.gen_mass_spring,
                "4 — Explain and Damping":                      ah_shm.gen_shm_explain,
            },
            "Waves": {
                "1 — The Travelling Wave Equation":     ah_waves.gen_travelling_wave,
                "2 — Phase Difference":                 ah_waves.gen_phase,
                "3 — Energy and Amplitude":             ah_waves.gen_wave_energy,
                "4 — Stationary Waves":                 ah_waves.gen_stationary,
                "5 — Explain":                          ah_waves.gen_waves_explain,
            },
            "Interference": {
                "1 — Optical Path Difference":          ah_int.gen_optical_path,
                "2 — Thin Films and Coated Lenses":     ah_int.gen_thin_film,
                "3 — Wedge Fringes":                    ah_int.gen_wedge,
                "4 — Young's Slits":                    ah_int.gen_young,
                "5 — Explain":                          ah_int.gen_interference_explain,
            },
            "Polarisation": {
                "1 — Brewster's Angle":                 ah_pol.gen_brewster,
                "2 — Explain":                          ah_pol.gen_polarisation_explain,
            },
            "Definitions": quanta_waves_ah_definitions,
        },
        "Skills": {
            "Scientific Prefixes": {
                "Name → Power of 10": gen_name_to_power,
                "Power of 10 → Name": gen_power_to_name,
                "Symbol → Name":      gen_symbol_to_name,
                "Name → Symbol":      gen_name_to_symbol,
            },
            "Rearranging Relationships": rearranging["AH"],
            "Proportional Thinking": skills_proportional.GENERATORS,
            "Inverse Square Laws": skills_proportional.INVERSE_SQUARE_AH,
        },
    },
}


# ── Newton's Laws simulator ───────────────────────────────────────────────────
# Attach the Newton's Laws simulator (core/data/newtons_laws_widget.html) to every
# question that links forces to motion (resultant force, F = ma, balanced/unbalanced
# forces, towing, lifts, slopes). Entries are (qualification, unit, topic, types or None
# for every question type in the topic).
from utils.widgets import with_newton_widget

_NEWTON_TOPICS = [
    ("S3", "Dynamics Part 2 (Forces)", "Unbalanced Forces", None),
    ("National 5", "Dynamics", "Forces",
        ["Explain — Comparing Forces", "Horizontal Forces", "Vertical Forces"]),
    ("Crash Higher", "Our Dynamic Universe", "Forces", None),
    ("Higher", "Our Dynamic Universe (Part 1)", "Towing", None),
    ("Higher", "Our Dynamic Universe (Part 1)", "Components of Vectors",
        ["Level 2 — Balancing Forces and Force from Acceleration",
         "Level 4 — Acceleration, Force and Angle on a Slope",
         "Level 5 — Sliding Up a Slope With Friction"]),
    ("Higher", "Our Dynamic Universe (Part 1)", "Effective Weight", None),
]


def _attach_newton_widget():
    for qual, unit, topic, types in _NEWTON_TOPICS:
        entry = QUAL_REGISTRY[qual][unit][topic]
        if callable(entry):
            QUAL_REGISTRY[qual][unit][topic] = with_newton_widget(entry)
            continue
        for qtype in (types or list(entry)):
            entry[qtype] = with_newton_widget(entry[qtype])


_attach_newton_widget()


# ── Heating-curve (specific latent heat) simulator ───────────────────────────
# core/data/specific_latent_heat_widget.html: heating curve for different materials.
from utils.widgets import with_latent_widget

_LATENT_TOPICS = [
    ("National 5", "Properties", "Heat",
        ["Specific Latent Heat", "Heating Then Boiling", "Latent Heat with Power",
         "Heating Curves and Heat Loss"]),
]


def _attach_latent_widget():
    for qual, unit, topic, types in _LATENT_TOPICS:
        entry = QUAL_REGISTRY[qual][unit][topic]
        for qtype in types:
            entry[qtype] = with_latent_widget(entry[qtype])


_attach_latent_widget()


# ── Exam Style ────────────────────────────────────────────────────────────────
# Each N5 and Higher unit has an "Exam Style" topic: multi-part questions in the
# style of SQA papers that cut across the unit's topics. Each part is tagged with
# the topic it tests. Unit assessments are drawn from these.

_EXAM_STYLE = {
    "National 5": {
        "Dynamics":    n5_dynamics.SCENARIOS,
        "Electricity": n5_electricity.SCENARIOS,
        "Radiation":   n5_radiation.SCENARIOS,
        "Waves":       n5_waves.SCENARIOS,
        "Space":       n5_space.SCENARIOS,
        "Properties":  n5_properties.SCENARIOS,
    },
    "Higher": {
        "Our Dynamic Universe (Part 1)": {**higher_odu.SCENARIOS_PART1, **higher_topic_exams_odu.TOPIC_SCENARIOS_ODU1},
        "Our Dynamic Universe (Part 2)": {**higher_odu.SCENARIOS_PART2, **higher_topic_exams_odu.TOPIC_SCENARIOS_ODU2},
        "Particles": {**higher_particles_waves.SCENARIOS_PARTICLES, **higher_topic_exams.TOPIC_SCENARIOS_PARTICLES},
        "Waves":     {**higher_particles_waves.SCENARIOS_WAVES, **higher_topic_exams.TOPIC_SCENARIOS_WAVES},
        "Electricity": {**higher_electricity.SCENARIOS, **higher_topic_exams_electricity.TOPIC_SCENARIOS_ELECTRICITY},
    },
    "Advanced Higher": {
        "Rotational Motion and Astrophysics": {**ah_rotational_astro.SCENARIOS, **ah_topic_exams.ROTATIONAL},
        "Quanta and Waves": {**ah_quanta_waves.SCENARIOS, **ah_topic_exams.QUANTA},
    },
}

for _qualification, _units in _EXAM_STYLE.items():
    for _unit, _scenarios in _units.items():
        QUAL_REGISTRY[_qualification][_unit][EXAM_STYLE] = dict(_scenarios)

# ── Particles / Waves tagging ───────────────────────────────────────────────
# Some generators are shared by both units, so each question (and its parts) is tagged with the unit it was
# asked in, which is what results are saved under.

def _in_unit(fn, unit):
    @functools.wraps(fn)
    def generate(level="N5"):
        q = fn(level=level)
        for item in [q, *q.parts]:
            item.topic = unit
        return q
    return generate


for _unit in ("Particles", "Waves"):
    for _name, _entry in QUAL_REGISTRY["Higher"][_unit].items():
        QUAL_REGISTRY["Higher"][_unit][_name] = (
            {k: _in_unit(f, _unit) for k, f in _entry.items()} if isinstance(_entry, dict)
            else _in_unit(_entry, _unit))
_standard_model = QUAL_REGISTRY["Crash Higher"]["Particles"]["Standard Model"]
for _style, _fn in _standard_model.items():
    _standard_model[_style] = _in_unit(_fn, "Particles")


# ── Advanced Higher hints ─────────────────────────────────────────────────────
# Every AH drill question and exam-style part gets a hint (utils/ah_hints.py). Definitions
# and Skills questions are recall or have their method in the notes, so they get none.
for _unit, _topics in QUAL_REGISTRY["Advanced Higher"].items():
    if _unit == "Skills":
        continue
    for _topic, _entry in _topics.items():
        if _topic == "Definitions":
            continue
        if isinstance(_entry, dict):
            _topics[_topic] = {_style: with_hints(_fn) for _style, _fn in _entry.items()}
        else:
            _topics[_topic] = with_hints(_entry)


# ── Light-gate set-up diagrams ──────────────────────────────────────────────
# Any question whose own text mentions a light gate is shown with a diagram of the set-up
# (matched to its wording), whichever generator produced it.

def _with_light_gate_diagram(fn):
    @functools.wraps(fn)
    def generate(level="N5"):
        q = fn(level=level)
        if q.metadata.get("diagram"):
            return q
        text = q.question_text
        if q.is_scenario:
            text = " ".join([q.scenario_context] + [p.question_text for p in q.parts])
        svg = light_gate_diagram(text)
        if svg:
            with_diagram(q, svg)
            for part in q.parts:
                part.metadata["scenario_diagram"] = svg
        return q
    return generate


for _units in QUAL_REGISTRY.values():
    for _topics in _units.values():
        for _name, _entry in _topics.items():
            if isinstance(_entry, dict):
                _topics[_name] = {k: _with_light_gate_diagram(f) for k, f in _entry.items()}
            else:
                _topics[_name] = _with_light_gate_diagram(_entry)

EXAM_TEST_QUESTIONS = 4
UNIT_ASSESSMENT_MAX_QUESTIONS = 6


def _entries(qualification, unit):
    return unit_entries(QUAL_REGISTRY, qualification, unit)


def get_topics(qualification):
    return list(QUAL_REGISTRY.get(qualification, {}).keys())


def get_question_types(qualification, topic):
    return list(_entries(qualification, topic).keys())


def get_sub_types(qualification, topic, question_type):
    entry = _entries(qualification, topic).get(question_type)
    if isinstance(entry, dict):
        return list(entry.keys())
    return None


_LEVEL_MAP = {"S3": "S3", "National 4": "N4", "National 5": "N5", "Higher": "Higher",
              "Advanced Higher": "AH"}


def is_exam_style_test(qualification, topic, question_type):
    return question_type == EXAM_STYLE and EXAM_STYLE in _entries(qualification, topic)


def test_length(qualification, topic, question_type):
    return EXAM_TEST_QUESTIONS if is_exam_style_test(qualification, topic, question_type) else 5


def make_test_generator(qualification, topic, question_type):
    """A generator for Test mode: deals every question style once (in random
    order) before any repeats, so a test covers the whole topic."""
    entry = _entries(qualification, topic)[question_type]
    if not isinstance(entry, dict):
        return lambda: generate_question(qualification, topic, question_type)
    level = _LEVEL_MAP.get(qualification, "N5")
    deck = []

    def generate():
        if not deck:
            deck.extend(random.sample(list(entry.values()), len(entry)))
        return deck.pop()(level=level)

    return generate


def multi_test_length(num_topics):
    """Questions in a test across several topics: 3 per topic, between 5 and 15."""
    return max(5, min(3 * num_topics, 15))


def make_multi_test_generator(qualification, topic, question_types):
    """A generator for a Test over several topics: deals every chosen topic once (in
    random order) before any repeats, so each topic is covered as evenly as possible."""
    generators = [make_test_generator(qualification, topic, qt) for qt in question_types]
    deck = []

    def generate():
        if not deck:
            deck.extend(random.sample(generators, len(generators)))
        return deck.pop()()

    return generate


def get_mixed_topics(qualification, unit):
    """Topics that Mixed Practice draws on: all of the unit's except its exam-style scenarios."""
    return [t for t in get_question_types(qualification, unit) if t != EXAM_STYLE]


def make_mixed_practice_generator(qualification, unit, topics):
    """Returns () -> (topic, question). Every topic comes up once (in random order) before any repeats,
    and the same topic is never dealt twice in a row."""
    generators = {t: make_test_generator(qualification, unit, t) for t in topics}
    deck, last = [], None

    def generate():
        nonlocal last
        if not deck:
            deck.extend(random.sample(list(generators), len(generators)))
            if len(deck) > 1 and deck[-1] == last:
                deck[0], deck[-1] = deck[-1], deck[0]
        last = deck.pop()
        return last, generators[last]()

    return generate


def has_unit_assessment(qualification, unit):
    return EXAM_STYLE in _entries(qualification, unit)


def build_unit_assessment(qualification, unit):
    """Exam-style questions from across the unit: scenarios are picked (in random order)
    to cover as many of the unit's topics as possible, up to UNIT_ASSESSMENT_MAX_QUESTIONS."""
    level = _LEVEL_MAP.get(qualification, "N5")
    candidates = [fn(level=level) for fn in _entries(qualification, unit)[EXAM_STYLE].values()]
    random.shuffle(candidates)
    chosen, covered = [], set()
    while candidates and len(chosen) < UNIT_ASSESSMENT_MAX_QUESTIONS:
        best = max(candidates, key=lambda q: len(set(q.metadata["covers"]) - covered))
        if not set(best.metadata["covers"]) - covered and len(chosen) >= 3:
            break
        candidates.remove(best)
        chosen.append(best)
        covered |= set(best.metadata["covers"])
    return chosen


# Units whose topics offer their own exam-style questions.
_TOPIC_EXAM_UNITS = {(qualification, unit) for qualification in ("Higher", "Advanced Higher")
                     for unit in _EXAM_STYLE[qualification]}


@functools.lru_cache(maxsize=None)
def _single_topic_scenarios(qualification, unit):
    """{topic: {name: generator}} for the unit's exam-style scenarios that test only that one topic."""
    found = {}
    for name, fn in _entries(qualification, unit)[EXAM_STYLE].items():
        covers = fn(level=_LEVEL_MAP[qualification]).metadata["covers"]
        if len(covers) == 1:
            found.setdefault(covers[0], {})[name] = fn
    return found


def get_topic_exams(qualification, unit, topic):
    """The exam-style questions on one topic, as {name: generator}; empty where there are none."""
    if (qualification, unit) not in _TOPIC_EXAM_UNITS:
        return {}
    return _single_topic_scenarios(qualification, unit).get(topic, {})


def make_topic_exam_generator(qualification, unit, topic):
    """For Test mode: deals each of the topic's exam-style questions once before any repeats."""
    scenarios = list(get_topic_exams(qualification, unit, topic).values())
    level = _LEVEL_MAP.get(qualification, "N5")
    deck = []

    def generate():
        if not deck:
            deck.extend(random.sample(scenarios, len(scenarios)))
        return deck.pop()(level=level)

    return generate


def generate_question(qualification, topic, question_type, sub_type=None):
    level = _LEVEL_MAP.get(qualification, "N5")
    entry = _entries(qualification, topic)[question_type]
    if isinstance(entry, dict):
        fn = entry[sub_type] if sub_type in entry else random.choice(list(entry.values()))
    else:
        fn = entry
    q = fn(level=level)
    # Exam-style parts keep the topic each one tests, so attempts are reported against it.
    if sub_type and question_type != EXAM_STYLE:
        q.question_type = sub_type
        if q.is_scenario:
            for part in q.parts:
                if part.metadata.get("type") != "explain":
                    part.question_type = sub_type
    return q


def generate_exam_question(qualification, unit, topic):
    """One exam-style question for a topic: a random one of the unit's exam-style scenarios that covers the
    topic, or, when none does (or the unit has none), a random question on the topic as a Test would give it.
    "Exam Style" itself gives one random scenario from the unit."""
    scenarios = _entries(qualification, unit).get(EXAM_STYLE)
    if scenarios and topic == EXAM_STYLE:
        return random.choice(list(scenarios.values()))(level=_LEVEL_MAP.get(qualification, "N5"))
    if scenarios:
        level = _LEVEL_MAP.get(qualification, "N5")
        covering = [q for q in (fn(level=level) for fn in scenarios.values()) if topic in q.metadata.get("covers", [])]
        if covering:
            return random.choice(covering)
    return make_test_generator(qualification, unit, topic)()


def generate_mixed_assignment(items):
    """One exam-style question per item ({qualification, topic (the unit), question_type (the topic)})."""
    return [generate_exam_question(i["qualification"], i["topic"], i["question_type"]) for i in items]


# ── Explain questions are written answers, marked by the pupil ───────────────
def _written(fn, sub_type):
    def generate(*args, **kwargs):
        return as_written(fn(*args, **kwargs), sub_type)

    return generate


def _make_explain_questions_written():
    for units in QUAL_REGISTRY.values():
        for entries in units.values():
            for name, entry in list(entries.items()):
                if name == "Definitions":
                    continue
                if isinstance(entry, dict):
                    entries[name] = {sub: _written(fn, sub) for sub, fn in entry.items()}
                else:
                    entries[name] = _written(entry, name)


_make_explain_questions_written()
