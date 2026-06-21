#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCommGroupInfo import KbdishCommGroupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaginationCommGroup(AlipayModel):
    list: Optional[List[KbdishCommGroupInfo]] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
    total_page: Optional[str] = None
