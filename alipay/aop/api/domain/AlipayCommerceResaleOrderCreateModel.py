#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ResaleAddressVO import ResaleAddressVO
from alipay.aop.api.domain.ResaleOrderItemVO import ResaleOrderItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceResaleOrderCreateModel(AlipayModel):
    address_info: Optional[ResaleAddressVO] = None
    item_info_list: Optional[List[ResaleOrderItemVO]] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_memo: Optional[str] = None
    order_title: Optional[str] = None
    out_order_id: Optional[str] = None
    service_category: Optional[str] = None
    source_id: Optional[str] = None
    user_id: Optional[str] = None
