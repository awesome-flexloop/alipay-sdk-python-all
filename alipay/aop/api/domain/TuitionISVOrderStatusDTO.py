#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVOrderStatusDTO(AlipayModel):
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    status_code: Optional[str] = None
    status_desc: Optional[str] = None
