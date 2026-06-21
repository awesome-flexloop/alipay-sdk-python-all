#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsultRefuseResponse(AlipayModel):
    channel: Optional[str] = None
    refuse_code: Optional[str] = None
    refuse_msg: Optional[str] = None
