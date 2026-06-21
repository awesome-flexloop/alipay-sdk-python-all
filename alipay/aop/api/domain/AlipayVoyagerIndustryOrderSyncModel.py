#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AmountDTO import AmountDTO
from alipay.aop.api.domain.Buyer import Buyer
from alipay.aop.api.domain.TravelItemInfo import TravelItemInfo
from alipay.aop.api.domain.TravelerLogisticsInfo import TravelerLogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayVoyagerIndustryOrderSyncModel(AlipayModel):
    buyer_info: Optional[Buyer] = None
    discount_amount: Optional[AmountDTO] = None
    ext_info: Optional[str] = None
    industry_code: Optional[str] = None
    item_order_list: Optional[List[TravelItemInfo]] = None
    logistics_info_list: Optional[List[TravelerLogisticsInfo]] = None
    open_id: Optional[str] = None
    order_amount: Optional[AmountDTO] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_amount: Optional[AmountDTO] = None
    payment_no: Optional[str] = None
    source_app: Optional[str] = None
    user_id: Optional[str] = None
