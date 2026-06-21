#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreativeDetail import CreativeDetail
from alipay.aop.api.domain.PageInfo import PageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PageCreative(AlipayModel):
    list: Optional[List[CreativeDetail]] = None
    pagination: Optional[PageInfo] = None
