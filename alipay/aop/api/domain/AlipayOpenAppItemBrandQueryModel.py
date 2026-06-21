#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemBrandQueryModel(AlipayModel):
    category_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    query: Optional[str] = None
