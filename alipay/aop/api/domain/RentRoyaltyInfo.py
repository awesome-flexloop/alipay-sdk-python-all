#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentPlan import RentPlan
from alipay.aop.api.domain.RentRoyalty import RentRoyalty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRoyaltyInfo(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    early_settle: Optional[str] = None
    early_settle_price: Optional[str] = None
    invest_app_id: Optional[str] = None
    invest_pid: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    plan_list: Optional[List[RentPlan]] = None
    royalty_list: Optional[List[RentRoyalty]] = None
    status: Optional[str] = None
