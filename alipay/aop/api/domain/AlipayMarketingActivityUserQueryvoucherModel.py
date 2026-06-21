#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityUserQueryvoucherModel(AlipayModel):
    activity_id: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    merchant_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_id: Optional[str] = None
