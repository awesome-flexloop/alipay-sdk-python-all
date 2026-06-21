#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductGroup import ProductGroup
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVenueOrderConfirmModel(AlipayModel):
    confirm_desc: Optional[str] = None
    confirm_status: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    product_group_list: Optional[List[ProductGroup]] = None
    total_amount: Optional[str] = None
