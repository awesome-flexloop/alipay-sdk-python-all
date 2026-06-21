#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ResaleOrderItemVO import ResaleOrderItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceResaleZmxyConsultModel(AlipayModel):
    item_info_list: Optional[ResaleOrderItemVO] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    service_category: Optional[str] = None
    source_id: Optional[str] = None
    user_id: Optional[str] = None
