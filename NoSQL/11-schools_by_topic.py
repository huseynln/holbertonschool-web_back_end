#!/usr/bin/env python3
"""salam"""


import pymongo


def schools_by_topic(mongo_collection, topic):
    """fdkfjsdaf
    dsfadsfasdflsdfsdfsdfsd
    fsdfsadfjkdfsdfjdsfjkffjkd
    fsjfkajfdafjlkdl"""

    return list(mongo_collection.find({"topics":topic}))
