#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcceptInfoVO(AlipayModel):
    accept_mode: Optional[str] = None
    verify_result: Optional[str] = None
