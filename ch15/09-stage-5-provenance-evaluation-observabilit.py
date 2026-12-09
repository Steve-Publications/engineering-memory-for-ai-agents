# Chapter 15 | Stage 5: Provenance, Evaluation, Observability and Security | python | source.md line 4246
class MemoryEvaluator:
    def __init__(self, store, test_dataset):
        self.store = store
        self.test_dataset = test_dataset  # List of {query, relevant_memory_ids}
    
    def evaluate_retrieval(self):
        precisions = []
        recalls = []
        
        for case in self.test_dataset:
            results = self.store.hybrid_search(case["query"], limit=10)
            result_ids = {r["id"] for r in results}
            relevant_ids = set(case["relevant_memory_ids"])
            
            # Precision@10
            hits = len(result_ids & relevant_ids)
            precisions.append(hits / 10)
            
            # Recall@10
            recalls.append(hits / len(relevant_ids)) if relevant_ids else recalls.append(0)
        
        return {
            "mean_precision_at_10": sum(precisions) / len(precisions),
            "mean_recall_at_10": sum(recalls) / len(recalls)
        }
