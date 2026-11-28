class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        queue = []
        courses_dict = {}
        counter = 0
        for i in range(numCourses):
            if i not in courses_dict:
                courses_dict[i] = set()
        for courses in prerequisites:
            courses_dict[courses[0]].add(courses[1])
        for key,value in courses_dict.items():
            if len(value) == 0:
                queue.append(key)
        while queue:
            course_id = queue.pop(0)
            for key, value in courses_dict.items():
                if course_id in value:
                    value.remove(course_id)
                    if not value:
                        queue.append(key)
            counter+=1
        return counter == numCourses
        