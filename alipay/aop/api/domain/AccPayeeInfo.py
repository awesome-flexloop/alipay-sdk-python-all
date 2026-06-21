#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccPayeeInfo(AlipayModel):
    payee_account: Optional[str] = None
    payee_name: Optional[str] = None
    payee_type: Optional[str] = None
