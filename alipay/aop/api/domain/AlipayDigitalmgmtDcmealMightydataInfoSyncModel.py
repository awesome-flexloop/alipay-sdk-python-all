#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DcmealDishDetail import DcmealDishDetail
from alipay.aop.api.domain.DcmealPayDetail import DcmealPayDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtDcmealMightydataInfoSyncModel(AlipayModel):
    biz_time: Optional[str] = None
    campus_name: Optional[str] = None
    city_name: Optional[str] = None
    dish_details: Optional[List[DcmealDishDetail]] = None
    meal_type: Optional[str] = None
    open_id: Optional[str] = None
    order_type: Optional[str] = None
    pay_details: Optional[List[DcmealPayDetail]] = None
    pay_type: Optional[str] = None
    restaurant_name: Optional[str] = None
    shop_name: Optional[str] = None
    term_document_id: Optional[str] = None
    term_name: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
    uuid: Optional[str] = None
