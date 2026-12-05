// Compute the row rank of each consecutive mod-seven matrix from standard input.
use ergodis::Matrix;
use std::io::{self, Read};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input)?;
    let mut words = input.split_whitespace();
    while let Some(label) = words.next() {
        let rows: usize = words.next().ok_or("missing row count")?.parse()?;
        let columns: usize = words.next().ok_or("missing column count")?.parse()?;
        let entries = (0..rows * columns)
            .map(|_| words.next().ok_or("missing entry")?.parse::<u8>().map_err(|_| "invalid entry"))
            .collect::<Result<Vec<_>, _>>()?;
        let matrix = Matrix::new::<7>(rows, columns, entries)?;
        let rank = matrix.canonical_row_basis::<7>()?.rows();
        println!("{label} rows={rows} columns={columns} rank={rank} deficiency={}", columns-rank);
    }
    Ok(())
}
