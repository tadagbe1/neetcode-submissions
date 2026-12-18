class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        def _floodFill(image, sr, sc, base_color, color, visited):
            m, n = len(image), len(image[0])
            if (sr < 0) or (sc < 0) or (sr >= m) or (sc >= n) or (sr, sc) in visited:
                return image
            if image[sr][sc] != base_color:
                visited.add((sr, sc))
                return image
            image[sr][sc] = color
            visited.add((sr, sc))

            image = _floodFill(image, sr+1, sc, base_color, color, visited)
            image = _floodFill(image, sr-1, sc, base_color, color, visited)
            image = _floodFill(image, sr, sc+1, base_color, color, visited)
            image = _floodFill(image, sr, sc-1, base_color, color, visited)

            return image

        base_color = image[sr][sc]
        return _floodFill(image, sr, sc, base_color, color, set())
        