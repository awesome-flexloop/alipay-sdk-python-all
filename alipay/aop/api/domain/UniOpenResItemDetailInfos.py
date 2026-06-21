#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UniOpenResItemDetailInfos(AlipayModel):
    default_settle_target: Optional[str] = None
    default_settle_type: Optional[str] = None
    merchant_type: Optional[str] = None
    smid: Optional[str] = None
    sub_merchant_order_id: Optional[str] = None
    user_wallet_id: Optional[str] = None
