#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosCookDishCateModel(AlipayModel):
    cate_dish_num: Optional[str] = None
    cate_id: Optional[str] = None
    cate_name: Optional[str] = None
    cate_sort: Optional[str] = None
