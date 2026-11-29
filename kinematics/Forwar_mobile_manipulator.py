from sympy import cos, sin, Matrix, N

theta1 = 0
theta2 = 0.3394665
theta3 = -1.488417

l0 = 0.044
l1 = 0.096
lef = 0.16965


A1 = Matrix([
    [cos(theta1), 0, sin(theta1), 0],
    [sin(theta1), 0, -cos(theta1), 0],
    [0, 1, 0, l0],
    [0, 0, 0, 1]
])


A2 = Matrix([
    [cos(theta2), -sin(theta2), 0, l1*cos(theta2)],
    [sin(theta2), cos(theta2), 0, l1*sin(theta2)],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])


A3 = Matrix([
    [cos(theta3), -sin(theta3), 0, lef*cos(theta3)],
    [sin(theta3), cos(theta3), 0, lef*sin(theta3)],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])


result = A1 * A2 * A3

# Display the final 4x4 transformation matrix
print("\nFinal Transformation Matrix : ")
print(N(result, 6))

