#PiApproximation


"""This program finds an approximation of Pi to the desired degree of accuracy by the infinite series equaling pi"""

print("We are finding the minimum number of terms needed to get an approximation of pi accurate within our error tolerance.")

error_tolerance = float(input("Input error tolerance: "))

k = 1

pi = 3.14159265358979323

print("Number of Terms \t Pi Approximation")

pi_approx = 0

counter = 1



while abs(pi-pi_approx) >= error_tolerance:
    pi_approx = ((4*(-1)**(k+1)))/((2*k)-1) + pi_approx
    
    print(counter,"\t\t\t\t\t",pi_approx)
    counter += 1
    k += 1

print(f"After {counter} terms, pi is approximately {pi_approx}")
print(f"Our error is {abs(pi-pi_approx)}, which is less than or equal to {error_tolerance}")
