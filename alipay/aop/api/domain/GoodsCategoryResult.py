#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsCategoryResult(AlipayModel):
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    level: Optional[str] = None
    parent_category_code: Optional[str] = None
