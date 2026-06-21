#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantApplyInfo import MerchantApplyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantSettleInInfo(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    indirect_period_card_status: Optional[str] = None
    last_apply_orders: Optional[List[MerchantApplyInfo]] = None
    mcc_code: Optional[str] = None
    merchant_id: Optional[str] = None
    name: Optional[str] = None
    period_card_status: Optional[str] = None
    status: Optional[str] = None
    xian_xiang_times_card_status: Optional[str] = None
