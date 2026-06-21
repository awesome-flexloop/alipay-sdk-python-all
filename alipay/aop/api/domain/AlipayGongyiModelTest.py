#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipayGongyiUserInfoTest import AlipayGongyiUserInfoTest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayGongyiModelTest(AlipayModel):
    buyer: Optional[str] = None
    buyer_email: Optional[str] = None
    price: Optional[str] = None
    seller: Optional[str] = None
    seller_email: Optional[str] = None
    userinfo: Optional[AlipayGongyiUserInfoTest] = None
