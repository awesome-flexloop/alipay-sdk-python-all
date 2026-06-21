#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomerWithPlatformUsersResponse(AlipayModel):
    cid: Optional[str] = None
    customer_name: Optional[str] = None
    id: Optional[str] = None
    passport_id: Optional[str] = None
