#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportQrpassVerifyQueryModel(AlipayModel):
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    user_id: Optional[str] = None
