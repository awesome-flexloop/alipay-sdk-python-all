#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Created on 2017-12-20

@author: liuqun
'''
from __future__ import annotations
from typing import Optional


class AopException(Exception):
    def __init__(self) -> None:
        self.code: Optional[str] = None
        self.msg: Optional[str] = None
        self.sub_code: Optional[str] = None
        self.sub_msg: Optional[str] = None

    def __str__(self, *args, **kwargs) -> str:
        sb = "code=" + str(self.code) + \
             " msg=" + str(self.msg) + \
             " sub_code=" + str(self.sub_code) + \
             " sub_msg=" + str(self.sub_msg)
        return sb


class WrongModelTypeException(Exception):
    pass


class RequestException(Exception):
    pass


class ResponseException(Exception):
    pass
