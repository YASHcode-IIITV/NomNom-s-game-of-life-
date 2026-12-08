
def get_neighbor_positions(cells, row, col, boundary="dead"):
    rows, cols = cells.shape

    if not (0 <= row < rows and 0 <= col < cols):
        raise IndexError("Cell outside grid")

    positions = []

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):

            if dr == 0 and dc == 0:
                continue

            # Calculate neighbor coordinates
            nr = row + dr
            nc = col + dc

            if boundary == "toroidal":
                nr %= rows
                nc %= cols

            elif boundary == "dead":
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

            else:
                raise ValueError("Unknown boundary type")

            positions.append((nr, nc))

    return positions


def count_neighbors(cells, row, col, boundary="dead"):
    positions = get_neighbor_positions(
        cells, row, col, boundary
    )

    count = 0

    for nr, nc in positions:
        count += int(cells[nr, nc])

    return count
