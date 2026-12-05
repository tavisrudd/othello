/* Exact factorisation for the bounded elliptic point-order path. */
static uint32_t power_mod_32(uint32_t base, uint32_t exponent, uint32_t modulus)
{
    uint64_t power = base % modulus;
    uint64_t result = 1;
    while (exponent != 0) {
        if ((exponent & 1) != 0)
            result = result * power % modulus;
        power = power * power % modulus;
        exponent >>= 1;
    }
    return (uint32_t)result;
}

/* Jaeschke's bases 2, 7 and 61 suffice below 4,759,123,141. */
static int point_order_is_prime(uint32_t value)
{
    if (value < 3 || (value & 1) == 0)
        return value == 2;

    uint32_t odd_part = value - 1;
    unsigned int exponent_of_two = 0;
    while ((odd_part & 1) == 0) {
        odd_part >>= 1;
        exponent_of_two++;
    }

    static const uint32_t bases[] = {2, 7, 61};
    for (unsigned int index = 0; index < sizeof(bases) / sizeof(bases[0]); index++) {
        uint32_t base = bases[index];
        if (base % value == 0)
            continue;
        uint32_t residue = power_mod_32(base, odd_part, value);
        if (residue == 1)
            continue;
        for (unsigned int step = 1; step < exponent_of_two && residue != value - 1; step++)
            residue = (uint32_t)((uint64_t)residue * residue % value);
        if (residue != value - 1)
            return 0;
    }
    return 1;
}

void ifactor(llint value, LIST *factors, int multiplicity, int trial_cutoff)
{
    if (value < 1 || value > 2000000000LL)
        errorit("Point-order multiple outside the supported range");
    if (value < TABLE_BOUND) {
        TABLE_FACTOR((int)value, multiplicity, factors);
        return;
    }

    uint32_t remaining = (uint32_t)TRIAL_DIV(value, factors, multiplicity, trial_cutoff);
    if (remaining == 0)
        return;

    unsigned int index = 0;
    while (PRIMES[index] != 0 && PRIMES[index] < trial_cutoff)
        index++;
    while (remaining > 1) {
        if (remaining < (uint32_t)TABLE_BOUND) {
            TABLE_FACTOR((int)remaining, multiplicity, factors);
            return;
        }
        if (point_order_is_prime(remaining)) {
            add_to_list(factors, remaining, multiplicity);
            return;
        }

        /* The current remainder is composite. Find its first divisor. */
        uint32_t prime;
        do {
            prime = (uint32_t)PRIMES[index++];
            if (prime == 0 || prime * prime > remaining)
                errorit("Incomplete prime table in point-order factorisation");
        } while (remaining % prime != 0);
        int exponent = 0;
        do {
            remaining /= prime;
            exponent++;
        } while (remaining % prime == 0);
        add_to_list(factors, prime, exponent * multiplicity);
    }
}

/* These controls exercise the same factor entry point used by point counting. */
void pilot_check_point_order_factors(void)
{
    static const struct {
        llint order;
        llint primes[4];
        int exponents[4];
    } cases[] = {
        {1662803, {1662803, 0}, {1}},
        {94779771, {3, 19, 1662803, 0}, {1, 1, 1}},
        {793157031, {3, 53, 1662803, 0}, {2, 1, 1}},
        {1022117, {1009, 1013, 0}, {1, 1}},
        {1018081, {1009, 0}, {2}},
    };
    for (unsigned int index = 0; index < sizeof(cases) / sizeof(cases[0]); index++) {
        LIST factors = {0};
        ifactor(cases[index].order, &factors, 1, 1000);
        for (unsigned int j = 0; j < 4; j++) {
            if (factors.p[j] != cases[index].primes[j])
                errorit("Point-order control returned an unexpected prime");
            if (factors.p[j] == 0)
                break;
            if (factors.e[j] != cases[index].exponents[j])
                errorit("Point-order control returned an unexpected exponent");
        }
    }
}
