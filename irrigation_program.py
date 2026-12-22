# Irrigation volume calculation
def calculate_volume(surface_ha, need_mm):
    return surface_ha*need_mm*10
def calculate_duration(volume_m3, flow_m3_h):
    return volume_m3/ flow_m3_h
def calculate_gross_depth(need_mm, efficiency):
      return need_mm / efficiency
print("Hello irrigation")
surface_ha=float(input("surface(ha) ="))
need_mm=float(input("water need (mm) ="))
efficiency=float(input("efficiency (0-1)="))
flow_m3_h = float (input("flow(m3/h)="))
gross_mm=calculate_gross_depth(need_mm, efficiency)
volume_m3 = calculate_volume(surface_ha , gross_mm)
print("water need (mm)=",need_mm)
print("gross depth (mm) =", round( gross_mm, 2))
print("volume(m3)=", round(volume_m3,2))
duration_h = calculate_duration(volume_m3, flow_m3_h)
print("Duration(h)=", round( duration_h, 2))
if duration_h>12:
       print("Too lon: split into shifts")
else:
       print("Duration ok")