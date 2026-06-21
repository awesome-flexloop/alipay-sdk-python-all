#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ProductSimpleInfo import ProductSimpleInfo
from alipay.aop.api.domain.VenueOrderTradeInfo import VenueOrderTradeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVenueOrderSyncModel(AlipayModel):
    create_time: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_order_id: Optional[str] = None
    out_sub_venue_id: Optional[str] = None
    out_venue_id: Optional[str] = None
    product_group_list: Optional[List[ProductSimpleInfo]] = None
    sub_venue_id: Optional[str] = None
    total_amount: Optional[str] = None
    trade_info_list: Optional[List[VenueOrderTradeInfo]] = None
    user_id: Optional[str] = None
    venue_id: Optional[str] = None
