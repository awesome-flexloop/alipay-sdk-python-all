#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityUserBatchqueryvoucherModel(AlipayModel):
    activity_id: Optional[str] = None
    belong_merchant_id: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    sender_merchant_id: Optional[str] = None
    user_id: Optional[str] = None
    voucher_status: Optional[str] = None
