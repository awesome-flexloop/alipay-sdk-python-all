#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppCategoryInfo(AlipayModel):
    first_category_id: Optional[str] = None
    first_category_name: Optional[str] = None
    second_category_id: Optional[str] = None
    second_category_name: Optional[str] = None
    third_category_id: Optional[str] = None
    third_category_name: Optional[str] = None
