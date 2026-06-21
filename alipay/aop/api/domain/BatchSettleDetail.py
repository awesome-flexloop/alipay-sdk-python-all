#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchSettleDetail(AlipayModel):
    amount: Optional[str] = None
    currency: Optional[str] = None
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    settle_account_id: Optional[str] = None
    settle_account_id_type: Optional[str] = None
    settle_account_open_id: Optional[str] = None
    settle_account_type: Optional[str] = None
    settle_entity_id: Optional[str] = None
    settle_entity_type: Optional[str] = None
    status: Optional[str] = None
    sub_merchant: Optional[SubMerchant] = None
