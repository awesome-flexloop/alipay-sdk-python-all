#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SellerSyncRentPayInfo import SellerSyncRentPayInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPlan(AlipayModel):
    actual_pay_time: Optional[str] = None
    buyout_price: Optional[str] = None
    expect_pay_time: Optional[str] = None
    installment_id: Optional[str] = None
    period: Optional[str] = None
    plan_status: Optional[str] = None
    rent_price: Optional[str] = None
    seller_sync_rent_pay_info: Optional[SellerSyncRentPayInfo] = None
    stage: Optional[str] = None
