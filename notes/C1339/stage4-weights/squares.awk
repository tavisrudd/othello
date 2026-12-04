# Convert the independently witnessed component incidences into cyclic square vertices.
/^component / {
    gsub(/[][,:]/, "")
    key = ($2 == 0 ? "D" $3 : "P" $2)
    offsets[key] = $5 " " $6 " " $7 " " $8 " " $9
}
/^node-pair / {
    plane_a = "P" $5
    plane_b = "P" $6
    first = "D" $7
    second = "D" $8
    if (!(plane_a in offsets && plane_b in offsets && first in offsets && second in offsets)) exit 1
    print offsets[plane_a], offsets[first], offsets[plane_b], offsets[second]
    count++
}
END { if (count != 45) exit 1 }
