def calculate_annualized_checkouts(book):
    bid, gen, year, ch = book
    if year == 2024:
        return ch
    yrs = 2024 - year
    avg = ch / yrs
    return avg


def find_most_popular_book(data):
    top_id = ""
    top_avg = 0

    for b in data:
        avg = calculate_annualized_checkouts(b)
        if avg > top_avg:
            top_avg = avg
            top_id = b[0]
        elif avg == top_avg:
            if b[0] < top_id:
                top_id = b[0]
    return top_id


def get_books_in_genre(data, gname):
    ids = []
    for b in data:
        if b[1] == gname:
            ids.append(b[0])
    ids.sort()
    return ids



def get_genre_circulation_summary(data):
    gsum = []

    for b in data:
        g = b[1]
        ch = b[3]

        for i in range(len(gsum)):
            if gsum[i][0] == g:
                gsum[i] = (g, gsum[i][1] + ch)
                break
        else:
            gsum.append((g, ch))

    gsum.sort()
    return gsum


def analyze_library(library_data):
    most_popular = find_most_popular_book(library_data)
    fantasy_books = get_books_in_genre(library_data, 'Fantasy')
    genre_summary = get_genre_circulation_summary(library_data)
    return (most_popular, fantasy_books, genre_summary)




library_data = [
    ('B101', 'Fantasy', 2001, 506),
    ('B205', 'Sci-Fi', 1999, 600),
    ('B102', 'Fantasy', 2015, 207),
    ('B301', 'Mystery', 2020, 100),
    ('B206', 'Sci-Fi', 2018, 144)
]

result = analyze_library(library_data)
print(result)