package app

type SQL struct{ title string }
type Search struct{ title string }

func Update(sql *SQL, search *Search, title string) {
  sql.title = title
  // bug: search index not updated
}

func Titles(sql *SQL, search *Search) (string, string) {
  return sql.title, search.title
}
