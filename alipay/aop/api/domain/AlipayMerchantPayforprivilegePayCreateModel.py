#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantPayforprivilegePayCreateModel(AlipayModel):
    member_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    payer_user_id: Optional[str] = None
    promotion_plan_id: Optional[str] = None
    recharge_amount: Optional[str] = None
    user_id: Optional[str] = None
