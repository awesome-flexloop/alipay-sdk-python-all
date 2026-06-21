#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BooKAttributesDTO import BooKAttributesDTO
from alipay.aop.api.domain.BookInfoVO import BookInfoVO
from alipay.aop.api.domain.BookOrderVO import BookOrderVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookOrderDetailVO(AlipayModel):
    attr_info: Optional[BooKAttributesDTO] = None
    book_infos: Optional[List[BookInfoVO]] = None
    book_order: Optional[BookOrderVO] = None
