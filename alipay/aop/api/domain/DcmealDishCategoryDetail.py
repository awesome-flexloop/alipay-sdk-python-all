#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DcmealDishCategoryDetail(AlipayModel):
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    category_no: Optional[str] = None
    parent_id: Optional[str] = None
    remark: Optional[str] = None
    restaurant_id: Optional[str] = None
    restaurant_name: Optional[str] = None
