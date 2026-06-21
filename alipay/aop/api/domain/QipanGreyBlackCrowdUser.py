#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QipanGreyBlackCrowdUser(AlipayModel):
    encrypt_alipay_id: Optional[str] = None
    encrypt_identity_card_id: Optional[str] = None
    encrypt_mobile_id: Optional[str] = None
    encrypt_type: Optional[str] = None
    storage_time: Optional[str] = None
    trade_no: Optional[str] = None
    user_tags: Optional[str] = None
