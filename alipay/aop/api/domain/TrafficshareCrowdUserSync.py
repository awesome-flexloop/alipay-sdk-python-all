#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficshareCrowdUserSync(AlipayModel):
    add_increment_flag: Optional[str] = None
    device_number: Optional[str] = None
    merchant_user_identity: Optional[str] = None
    operation_type: Optional[str] = None
    phone_number: Optional[str] = None
