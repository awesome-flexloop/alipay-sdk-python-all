#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopCategoryConfigInfo(AlipayModel):
    id: Optional[str] = None
    is_leaf: Optional[str] = None
    level: Optional[str] = None
    link: Optional[str] = None
    nm: Optional[str] = None
