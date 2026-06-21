#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentSignNotifyVO(AlipayModel):
    auth_no: Optional[str] = None
    sign_product: Optional[str] = None
    sign_time: Optional[str] = None
