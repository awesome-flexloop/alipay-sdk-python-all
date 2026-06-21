#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BsSupplyDiscountInfo import BsSupplyDiscountInfo
from alipay.aop.api.domain.BsSupplyItemInfo import BsSupplyItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsSupplyInfo(AlipayModel):
    benefit_discount: Optional[BsSupplyDiscountInfo] = None
    benefit_item_info: Optional[BsSupplyItemInfo] = None
    description_doc: Optional[str] = None
    sub_type: Optional[str] = None
    suppl_type: Optional[str] = None
    supply_id: Optional[str] = None
    supply_name: Optional[str] = None
