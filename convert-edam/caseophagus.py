"""
    A script that uses rdflib to load and extract data from owl files.
    Outputs contain the selected attributes as columns.
    The selected attributes are: ID, Label, Definition and Parents.

    This implementation assumes a fixed number of parents.

    inputs:
        - the path to the owl file (can be a url).
        - the path where output will be written.
        - the number of parents to concatenate in the parents column in the output.

    output:
        - a turtle file with the full ontology
        - csv and tsv files with the full ontology: full.csv / tsv
        - csv and tsv files with the selected attributes: selected.csv / tsv
        - csv and tsv files with the selected attributes and parents merged into a single column: merged_parents.csv / tsv, the parents are separated by the '|' character.
"""

from rdflib import Graph
import pandas as pan
import sys
from rdfpandas.graph import to_dataframe

# by default fetch the EDAM.owl from the official website:
path_to_owlfile = 'https://edamontology.org/EDAM.owl'
output_path="./"
n_parents=5
# if an argument is provided use that instead of the default
args = sys.argv[:]
if len(args) >= 2:
    path_to_owlfile = args[1]
    if len(args) >= 3:
        output_path = args[2]
        if len(args) >= 4:
            n_parents = args[3]

# print(rdflib.__version__)
# 1. Load data
print("# Loading owl file from: ", path_to_owlfile)
g = Graph()
g.parse(path_to_owlfile)

# save turtle file
full_edam_turtle = g.serialize(format = 'turtle')
with open("edam_full.ttl", "w") as output_turtle_file:
    output_turtle_file.write(full_edam_turtle)

# dataframe from 
df = to_dataframe(g)

# select only owl:Class objects
# rdf:type{URIRef}
df = df[ df['rdf:type{URIRef}'] == 'owl:Class' ]

df.to_csv( output_path+'full.csv', index = True, index_label = "@id")
df.to_csv( output_path+'full.tsv', sep="\t", index = True, index_label = "@id")

# rename columns to remove unnecessary string '{Literal}'
df.columns = df.columns.str.replace("{Literal}", "", regex=False)

# 2. Select relevant columns
#  definition, label and parents
selected_columns = 'oboInOwl:hasDefinition rdfs:label'.split()
selected_columns += [ 'rdfs:subClassOf{URIRef}['+str(k)+']' for k in range(n_parents)]

print("# Selected columns:\n  ", selected_columns)
dg = df[selected_columns].copy()
dg[selected_columns]=dg[selected_columns].astype("string").fillna("")
# write output
dg.to_csv( output_path+'selected.csv', index = True, index_label = "@id")
dg.to_csv( output_path+'selected.tsv', sep="\t", index = True, index_label = "@id")

# 3. Merge subclasses into parents
print("# Merge subclasses into parents. ")
dg['parents'] = dg['rdfs:subClassOf{URIRef}[0]']
for i in range(1,n_parents):
    dg['parents'] = dg['parents'].str.cat(dg['rdfs:subClassOf{URIRef}['+str(i)+']'], sep='|')
dg['parents'] = dg['parents'].str.rstrip("|")
dh=dg[['oboInOwl:hasDefinition', 'rdfs:label', 'parents']]
# write output
dh.to_csv( output_path+'merged_parents.csv', index = True, index_label = "@id")
dh.to_csv( output_path+'merged_parents.tsv', sep="\t", index = True, index_label = "@id")

print("# Done.")
