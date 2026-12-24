# ===================================================================================== INTRO
p = page('Multicore Architecture One Shot', 0, kind='cover')
beat(p, '''Welcome to the complete one shot of Multicore Architecture and Programming. This one video covers the full syllabus for Anna University, both B.E. and M.E., and also VTU, JNTU and other universities. Every topic is explained in simple words, with diagrams, code and numericals.''')
beat(p, '''At the end of every unit, you'll also get the important exam questions for that unit. So keep a notebook ready, and watch till the end. Let's start.''')

p = page('One Video, Every University', 0)
beat(p, '''First, the map of the syllabus. Almost every university teaches this subject in five units. Unit one: multi-core processors, the hardware. Unit two: the challenges of parallel programs, like data races and deadlocks. Unit three: shared memory programming with Open M P. Unit four: distributed memory programming with M P I. And unit five: two full case studies, the n-body solver and tree search.''',
     Tab(180, L(0) - 34, [150, 640, 770], 70, [['Unit', 'Anna Univ (CS6801 / CS8083 / CP4292)', 'Extra topics in VTU, JNTU and others'],
                                              ['I', 'Multi-core processors', "Amdahl & Gustafson, hyper-threading"],
                                              ['II', 'Parallel program challenges', 'POSIX threads, priority inversion'],
                                              ['III', 'Shared memory: OpenMP', 'scheduling, reduction, env. variables'],
                                              ['IV', 'Distributed memory: MPI', 'communicators, collectives'],
                                              ['V', 'Parallel program development', 'false sharing, non-blocking ideas']],
         color='blue', size=28))
beat(p, '''Some universities add a few extra topics, like Amdahl's and Gustafson's laws, POSIX threads, priority inversion and false sharing. Don't worry: all of them are inside this video too. So whatever your university, you're covered.''',
     T(8, 'All the extra topics are covered here too.', size=36, font='bold', color='green'),
     T(9, 'Course code CS6801 (R2013), CS8083 (R2017), CP4292 (M.E. R2021)', size=30, color='blue'),
     Stamp(1500, 110, 'ALL UNIV.', rot=-6))
