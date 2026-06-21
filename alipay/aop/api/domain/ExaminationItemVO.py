#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExaminationDiscount import ExaminationDiscount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationItemVO(AlipayModel):
    amount_discount_amount: Optional[str] = None
    amount_item: Optional[str] = None
    consumable_amount: Optional[str] = None
    discount: Optional[ExaminationDiscount] = None
    drug_amount: Optional[str] = None
    item_code: Optional[str] = None
    price_sale: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
