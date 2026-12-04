# Replay of the ARCHIVE prime stream and moment collector (archive code), compared with this audit.
# Prerequisites in ${WORK}/replay: stream, moments compiled from verification/hecke_prime_stream.c and
# hecke_prime_moments.cpp (cc -O3 -std=c11 ... -lpari; c++ -O3 -std=c++17 ... -lgmpxx -lgmp), and
# traces.txt from: python3 -I replay_compare.py traces ${WORK}/x4e8.table traces.txt
set -e
cd ${WORK}/replay
time (seq 0 79 | xargs -P 8 -I{} sh -c 'i={}; lo=$((5000000*i+1)); [ $lo -lt 2 ] && lo=2; ./stream $lo $((5000000*(i+1))) > $(printf %02d $i).bin')
time ./moments traces.txt $(for i in $(seq 0 79); do printf '%02d.bin ' $i; done) > moments.txt
sha256sum moments.txt
python3 -I /home/tavis/src/othello/notes/C1322/computational-audit/hecke-value/replay_compare.py compare ${WORK}/x4e8.codes .
