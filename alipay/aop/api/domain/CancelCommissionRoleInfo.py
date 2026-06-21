#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CancelCommissionRoleInfo(AlipayModel):
    role_alipay_account: Optional[str] = None
    role_level: Optional[str] = None
