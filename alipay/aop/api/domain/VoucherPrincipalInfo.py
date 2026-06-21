#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherPrincipalInfo(AlipayModel):
    brand_id: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    tiny_app_id: Optional[str] = None
