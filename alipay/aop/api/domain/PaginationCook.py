#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCookInfo import KbdishCookInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaginationCook(AlipayModel):
    list: Optional[List[KbdishCookInfo]] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
    total_page: Optional[str] = None
