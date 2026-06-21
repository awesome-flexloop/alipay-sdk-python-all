#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureAdmitDetailResultDTO(AlipayModel):
    echo_key: Optional[str] = None
    risk_code: Optional[str] = None
    risk_desc: Optional[str] = None
    risky: Optional[str] = None
