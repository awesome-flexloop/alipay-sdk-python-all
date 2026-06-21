#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CourseSKUInfo(AlipayModel):
    course_num: Optional[str] = None
    cur_price: Optional[str] = None
    ori_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    stock_num: Optional[str] = None
