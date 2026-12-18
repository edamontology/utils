# Extracts owl:Class IDs and their inSubset declarations (from a predefined list of subsets). And creation dates.
#  Input: OWL file in RDF/XML.
#  Outputs:
#    * <subset>.tsv file for each hardcoded subset, with 2 columns:
#      * ID
#      * subset tag (present or missing)
#    * creation_dates.tsv file, with 2 columns:
#      * ID
#      * creation date (present or missing)

file_path=$1

grep -E 'Class rdf:about|oboInOwl:inSubset rdf:resource="http://edamontology.org/bio' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*inSubset rdf:resource="http:\/\/edamontology\.org\/(.+)".*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    > bio.tsv

grep -E 'Class rdf:about|oboInOwl:inSubset rdf:resource="http://edamontology.org/imaging' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*inSubset rdf:resource="http:\/\/edamontology\.org\/(.+)".*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    > imaging.tsv

grep -E 'Class rdf:about|oboInOwl:inSubset rdf:resource="http://edamontology.org/data' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*inSubset rdf:resource="http:\/\/edamontology\.org\/(.+)".*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    > data.tsv

grep -E 'Class rdf:about|oboInOwl:inSubset rdf:resource="http://edamontology.org/format' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*inSubset rdf:resource="http:\/\/edamontology\.org\/(.+)".*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    > formats.tsv

grep -E 'Class rdf:about|oboInOwl:inSubset rdf:resource="http://edamontology.org/topic' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*inSubset rdf:resource="http:\/\/edamontology\.org\/(.+)".*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    > topics.tsv

grep -E 'Class rdf:about|oboInOwl:inSubset rdf:resource="http://edamontology.org/operation' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*inSubset rdf:resource="http:\/\/edamontology\.org\/(.+)".*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    > operations.tsv

grep -E 'Class rdf:about|oboInOwl:creation_date' $file_path  \
    | sed -E 'N; s/.*about="(.+)".*\n.*creation_date>(.+)<.*/\1\t\2/g; P; D'  \
    | sed -E 's/.*about="(.+)".*/\1/g'  \
    | sed -e '/creation_date/d'  \
    > creation_dates.tsv
