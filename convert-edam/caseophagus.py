# use rdflib to load and extract data from owl files
#
#

from rdflib import Graph
import pandas as pan
import sys
from rdfpandas.graph import to_dataframe

# by default fetch the EDAM.owl from the official website:
path_to_owlfile = 'https://edamontology.org/EDAM.owl'
# if an argument is provided use that instead of the default
args = sys.argv[:]
if len(args) >= 2:
    path_to_owlfile = args[1]

# print(rdflib.__version__)
# 1. Load data
print("# loading file from: ", path_to_owlfile)
g = Graph()
g.parse(path_to_owlfile)

# save turtle file
full_edam_turtle = g.serialize(format = 'turtle')
with open("edam_dev.ttl", "w") as output_turtle_file:
    output_turtle_file.write(full_edam_turtle)

# dataframe from 
df = to_dataframe(g)
df.to_csv('test.csv', index = True, index_label = "@id")

# select some columns
selected_columns = 'oboInOwl:hasDefinition{Literal} rdfs:label{Literal}'.split()
selected_columns += [ 'rdfs:subClassOf{URIRef}['+str(k)+']' for k in range(5)]
# selected_columns += ' '.join( 'rdfs:subClassOf{URIRef}[{'+str(k)+'}]' for k in range(5))
dg = df[selected_columns]
# dg = df['oboInOwl:hasDefinition{Literal} rdfs:label{Literal}'.split()]
# dg = df['@id oboInOwl:hasDefinition{Literal} rdfs:label{Literal}'.split()]
# dg = df['@id oboInOwl:hasDefinition{Literal} rdfs:label{Literal} rdf:about{Literal} abbreviation{Literal}'.split()]
# dg = df['@id oboInOwl:hasDefinition{Literal} rdfs:label{Literal} rdf:about{Literal} abbreviation{Literal}'.split()]
dg.to_csv('selected.csv', index = True, index_label = "@id")

