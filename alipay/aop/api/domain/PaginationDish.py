#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishInfo import KbdishInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaginationDish(AlipayModel):
    list: Optional[List[KbdishInfo]] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
    total_page: Optional[str] = None
