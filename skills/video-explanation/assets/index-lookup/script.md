# How does a database find order 42?

## search {lead=0}
Where's order {42|forty two}? [#scan] Do we really have to check every row?

## scan
A table scan can do just that. [#start] Watch the search pass each order until it finds [#hit] our match. Imagine doing this for a million orders.

## branch
A database can keep a separate map called a [#index] B-tree index. [#split] In this example, the first split is at forty. [#right] Our number is bigger, so we follow the right branch.

## lookup
Here the numbers are sorted. [#key] The entry for {42|forty two} points to a row in the original table. [#follow] Follow that pointer and [#found] there's our order.

## cost {hold=1}
So why not index everything? [#insert] Each new order needs space in the table [#update] and an entry in the index. [#trade] Faster lookups can mean more work on every insert.
