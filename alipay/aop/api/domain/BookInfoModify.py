#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookInfoModify(AlipayModel):
    book_table_position: Optional[str] = None
    book_timeout: Optional[str] = None
