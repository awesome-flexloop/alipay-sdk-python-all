#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LmCategoryVO(AlipayModel):
    category_id: Optional[str] = None
    leaf: Optional[str] = None
    level: Optional[str] = None
    name: Optional[str] = None
    parent_id: Optional[str] = None
