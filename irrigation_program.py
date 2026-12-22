# Irrigation volume calculation
def calculate_volume(surface_ha, need_mm):
    return surface_ha*need_mm*10
def calculate_duration(volume_m3, flow_m3_h):
    return volume_m3/ flow_m3_h
print("Hello irrigation")
surface_ha=float(input("surface(ha) ="))
need_mm=float(input("water need (mm) ="))
volume_m3 = calculate_volume(surface_ha , need_mm)
print("water need (mm)=",need_mm)
print("volume(m3)=", volume_m3)
flow_m3_h=float(input("flow(m3/h)="))
duration_h = calculate_duration(volume_m3, flow_m3_h)
print("Duration(h)=", duration_h)
if duration_h>12:
       print("Too lon: split into shifts")
else:
       print("Duration ok")