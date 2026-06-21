#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchDetailsByInviterResItem import SearchDetailsByInviterResItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchDetailsByInviterRes(AlipayModel):
    res_items: Optional[List[SearchDetailsByInviterResItem]] = None
