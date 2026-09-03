x = int(input("enter initial value for x:"))
y = int(input("enter initial value for x:"))
z = int(input("enter initial value for x:"))

for i in range(10):

    x_new = (12 - y - z) / 10
    y_new = (13 - 2 * x_new - z) / 10
    z_new = (14 - 2 * x_new - 2 * y_new) / 10

    x = x_new
    y = y_new
    z = z_new

    print(i + 1, x, y, z)
