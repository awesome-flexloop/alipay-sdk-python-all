#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieListPaginator(AlipayModel):
    page_count: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    total: Optional[str] = None
