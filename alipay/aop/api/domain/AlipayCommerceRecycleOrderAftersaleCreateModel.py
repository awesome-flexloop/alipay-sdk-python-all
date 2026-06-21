#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSubOrderAfterSaleCreateVO import RecycleSubOrderAfterSaleCreateVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderAftersaleCreateModel(AlipayModel):
    after_sale_reason: Optional[str] = None
    after_sale_type: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    sub_order_after_sale_create_list: Optional[List[RecycleSubOrderAfterSaleCreateVO]] = None
    user_id: Optional[str] = None
