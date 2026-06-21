#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CareertrainingsaasCategoryVO(AlipayModel):
    category_id: Optional[str] = None
    category_level: Optional[str] = None
    category_name: Optional[str] = None
    category_parent_id: Optional[str] = None
    category_sort: Optional[str] = None
