#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentDetail import RentDetail
from alipay.aop.api.domain.RentPlan import RentPlan
from alipay.aop.api.domain.RentRoyalty import RentRoyalty
from alipay.aop.api.domain.SimpleOrderInfo import SimpleOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentInfo(AlipayModel):
    biz_order_id: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyout_price: Optional[str] = None
    early_settle: Optional[str] = None
    early_settle_price: Optional[str] = None
    early_settle_time: Optional[str] = None
    end_time: Optional[str] = None
    invest_app_id: Optional[str] = None
    invest_pid: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_uscc: Optional[str] = None
    order_info: Optional[SimpleOrderInfo] = None
    out_order_id: Optional[str] = None
    plan_list: Optional[List[RentPlan]] = None
    price_info: Optional[str] = None
    rent_detail_list: Optional[List[RentDetail]] = None
    rent_id: Optional[str] = None
    rent_status: Optional[str] = None
    royalty_list: Optional[List[RentRoyalty]] = None
    seller_id: Optional[str] = None
    smid: Optional[str] = None
    start_time: Optional[str] = None
