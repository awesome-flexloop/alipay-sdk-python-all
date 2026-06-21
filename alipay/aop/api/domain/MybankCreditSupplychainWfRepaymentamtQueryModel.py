#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainWfRepaymentamtQueryModel(AlipayModel):
    scene: Optional[str] = None
    sellerid: Optional[str] = None
    site: Optional[str] = None
    siteuserid: Optional[str] = None
