#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationDcsMerchantqrcodeQueryModel(AlipayModel):
    apply_merchant_pid: Optional[str] = None
    isv_pid: Optional[str] = None
    merchant_pid: Optional[str] = None
    plan_id: Optional[str] = None
    role_id: Optional[str] = None
