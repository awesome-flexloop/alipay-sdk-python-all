#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QipanMerchantCrowdUser(AlipayModel):
    alipay_app_id: Optional[str] = None
    encrypt_identity_id: Optional[str] = None
    encrypt_identity_type: Optional[str] = None
