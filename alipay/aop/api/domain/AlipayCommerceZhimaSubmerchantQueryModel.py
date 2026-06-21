#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceZhimaSubmerchantQueryModel(AlipayModel):
    settle_alipay_login_id: Optional[str] = None
