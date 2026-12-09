def retrieve_documents(
    vector_store,
    query
):

    docs = vector_store.max_marginal_relevance_search(
        query=query,
        k=5,
        fetch_k=20
    )

    score_results = (
        vector_store.similarity_search_with_score(
            query=query,
            k=1
        )
    )

    return docs, score_results