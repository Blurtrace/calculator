#FIGURAS DE EJEMPLO CON SUS CAMPOS
#Variables
#2D FIGURES

#-Right-Triangle
angle_1       = 0
angle_2       = 0
angle_3       = 0
base_tri      = 0
heigh_tri     = 0
side_tr_1     = 0
side_tr_2     = 0
side_tr_3     = 0
perimeter_tr  = side_tr_1 * 3
area_tr       = (base_tri * heigh_tri)/2


#-Rectangle

base_rec      = 0
heigh_rec     = 0
perimeter_rec = 2 * ( base_rec + heigh_rec)
area_rec      = base_rec * heigh_rec


#-Trapeze

side_tra_1    = 0  #This is the higher base
side_tra_2    = 0  #This is the lower baser
side_tra_3    = 0
heigh_tra     = 0
perimeter_tra = side_tra_1 + side_tra_2 + (side_tra_3 * 2)
area_tra      = ((side_tra_1 + side_tra_2) * heigh_tra) / 2


#-Circle

pi                    = 3.1416
diameter_circ_2       = 0 
diameter_circ         = 2* diameter_circ_2   #Diameter in case the user doesn't inserts the radio
radius                = 0
perimeter_circle_calc = 2 * pi * radius


#-Diamond

side_dia       = 0
diagonal_m     = 0  #Higher diagonal
diagonal_mi    = 0  #Lower diagonal
perimeter_dia  = side_dia * side_dia
area_dia       = (diagonal_m * diagonal_mi) / 2


#3D FIGURES

#-Sphere
radius_sp         = 0
diameter_sph      = 0
diameter_sph_calc = radius_sp * 2
radius_sph_calc   = diameter_sph / 2
volume_sphere     = (4/3) * (pi * (radius_sp ** 3)) 
area_sph          = 4 * pi * (radius_sp ** 2)


#-Cube 

side_cube     = 0
area_cube     = 6 * (side_cube ** 2)
diagonal_calc = side_cube * (3 ** 0.5)
volume_cube   = side_cube ** 3


#Cylinder

heigh_cyl       = 0
radius_cyl      = 0
volume_cyl      = pi * (radius_cyl ** 2) * heigh_cyl
sup_area_cyl    = (2 * (pi ** 2)) + (2 * pi * heigh_cyl) # Superior area
lateral_are_cyl = 2 * pi * radius_cyl * heigh_cyl        # Lateral area


# Square pyramid

base_sq_py     = 0
heigh_sq_py    = 0
apothem        = 0
apothem_calc   = (heigh_sq_py**2 + (base_sq_py/2)**2) ** 0.5  #Apothem calculator in case user doenst insert apothem
sup_area_sq_py = (base_sq_py + 2) * base_sq_py + apothem


#-------------------------------------------------------#
#-------------------------------------------------------#

