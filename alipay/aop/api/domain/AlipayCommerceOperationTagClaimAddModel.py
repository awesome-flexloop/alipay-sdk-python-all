#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTagClaimAddModel(AlipayModel):
    alipay_account: Optional[str] = None
    qrcode_list: Optional[str] = None
    store_id: Optional[str] = None
    store_id_type: Optional[str] = None
