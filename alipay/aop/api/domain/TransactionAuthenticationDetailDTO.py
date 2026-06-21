#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransactionAuthenticationDetailDTO(AlipayModel):
    authentication_mechanisms: Optional[str] = None
    pin_format: Optional[str] = None
