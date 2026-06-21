#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleQuestion import RecycleQuestion
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleItemInfo(AlipayModel):
    assess_amount: Optional[str] = None
    assess_amount_max: Optional[str] = None
    assess_amount_min: Optional[str] = None
    brand_code: Optional[str] = None
    category_code: Optional[str] = None
    pre_assess_amount: Optional[str] = None
    product_code: Optional[str] = None
    product_item_id: Optional[str] = None
    product_name: Optional[str] = None
    question_list: Optional[List[RecycleQuestion]] = None
