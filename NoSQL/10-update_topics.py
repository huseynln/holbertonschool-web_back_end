#!/usr/bin/env python3
"""salam"""


import pymongo


def update_topics(mongo_collection, name, topics):
    """wrwefasfsdfsad
    fasfsadfdsfsdfdsfdsd
    fdsafdasfdfd
    fdsafdfsdf34f34r34315
    4
    rfsfsdfdsdfds
    3434"""

    mongo_collection.update_many(
    {"name": name},
    {"$set": {"topics": topics}}
    )
