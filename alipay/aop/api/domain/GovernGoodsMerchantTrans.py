#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GovernGoodsMerchantTrans(AlipayModel):
    error_transaction_id: Optional[str] = None
    manual_trans_count: Optional[str] = None
    merchant_id: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    task_type: Optional[str] = None
    trans_count: Optional[str] = None
