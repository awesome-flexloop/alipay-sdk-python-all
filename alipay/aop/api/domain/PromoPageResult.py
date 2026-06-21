#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoPageResult(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
    total_pages: Optional[str] = None
