#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Paginator(AlipayModel):
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    total_items: Optional[str] = None
