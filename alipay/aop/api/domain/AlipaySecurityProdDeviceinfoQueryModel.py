#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdDeviceinfoQueryModel(AlipayModel):
    biz_name: Optional[str] = None
    terminal_type: Optional[str] = None
    token_id: Optional[str] = None
