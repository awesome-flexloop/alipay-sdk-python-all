#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PurchaseInfo(AlipayModel):
    bind_wallet_id: Optional[str] = None
    bind_wallet_type: Optional[str] = None
    pay_relation_openid: Optional[str] = None
    pay_relation_uid: Optional[str] = None
