class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:

        sorted_scores = sorted(score, reverse=True)

        rank_map = {}

        for i, value in enumerate(sorted_scores):

            rank = i + 1

            if rank == 1:
                rank_map[value] = "Gold Medal"

            elif rank == 2:
                rank_map[value] = "Silver Medal"

            elif rank == 3:
                rank_map[value] = "Bronze Medal"

            else:
                rank_map[value] = str(rank)

        result = []

        for value in score:
            result.append(rank_map[value])

        return result
        