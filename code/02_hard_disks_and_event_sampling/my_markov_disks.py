import random, math, pylab, os

def show_conf(L, sigma, title, fname):
    pylab.axes()
    for [x, y] in L:
        for ix in range(-1, 2):
            for iy in range(-1, 2):
                cir = pylab.Circle((x + ix, y + iy), radius=sigma,  fc='r')
                pylab.gca().add_patch(cir)
    pylab.axis('scaled')
    pylab.title(title)
    pylab.axis([0.0, 1.0, 0.0, 1.0])
    pylab.savefig(fname)
    pylab.show()
    pylab.close()

def dist(x,y):
    d_x = abs(x[0] - y[0]) % 1.0
    d_x = min(d_x, 1.0 - d_x)
    d_y = abs(x[1] - y[1]) % 1.0
    d_y = min(d_y, 1.0 - d_y)
    return  math.sqrt(d_x**2 + d_y**2)

N_sqrt = 8
N = N_sqrt ** 2

#eta must be smaller than 0.7854
eta = 0.72

sigma = math.sqrt( eta / (N* math.pi))
delxy = 1.0 / (2.0 * N_sqrt)
filename = 'disk_configuration_N%i_eta%.2f.txt' % (N, eta)

if os.path.isfile(filename):
    f = open(filename, 'r')
    L = []
    for line in f:
        a, b = line.split()
        L.append([float(a), float(b)])
    f.close()
    print 'starting from file', filename
else:
    L = [[delxy + i * 2.0*delxy, delxy + j * 2.0*delxy] for i in range(N_sqrt) for j in range(N_sqrt)]
    f = open(filename, 'w')
    for a in L:
        f.write(str(a[0]) + ' ' + str(a[1]) + '\n')
    f.close()
    print 'starting from the new initial configuration'

show_conf(L, sigma, ' %d Disks-Periodic Boundaries-Initially' % N, '%d_disks_initial.png' % N)

delta = 0.4 * sigma
n_steps = 10000
for steps in range(n_steps):
    a = random.choice(L)
    b = [a[0] + random.uniform(-delta, delta), a[1] + random.uniform(-delta, delta)]
    min_dist = min(dist(c,b) for c in L if c != a)
    box_cond = min(b[0], b[1]) < 0.0 or max(b[0], b[1]) > 1.0
    if box_cond:
        b[0]=b[0]%1.0
        b[1]=b[1]%1.0
    if min_dist > 2.0 * sigma:
        a[:] = b

show_conf(L, sigma, ' %d Disks-Periodic Boundaries' % N, '%d_disks_final.png' % N) 

#file_2 = 'final_configuration.txt'

f = open(filename, 'w')
for a in L:
   f.write(str(a[0]) + ' ' + str(a[1]) + '\n')
f.close()
