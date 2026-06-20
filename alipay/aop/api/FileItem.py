#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Created on 2017-12-20

@author: liuqun
'''
from __future__ import annotations
from typing import Optional
from alipay.aop.api.util.CommonUtils import get_mime_type


class FileItem(object):

    def __init__(self, file_name: Optional[str] = None, file_content: Optional[bytes] = None,
                 mime_type: Optional[str] = None) -> None:
        self._file_name: Optional[str] = file_name
        self._file_content: Optional[bytes] = file_content
        self._mime_type: Optional[str] = mime_type

    def get_file_name(self) -> Optional[str]:
        return self._file_name

    def get_file_content(self) -> Optional[bytes]:
        return self._file_content

    def get_mime_type(self) -> str:
        if not self._mime_type:
            self._mime_type = get_mime_type(self.get_file_content())
        return self._mime_type
