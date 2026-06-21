#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcTransAccountCreateModel(AlipayModel):
    account_type: Optional[str] = None
    enterprise_id: Optional[str] = None
    scene: Optional[str] = None
