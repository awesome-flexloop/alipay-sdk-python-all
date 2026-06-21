#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VulList(AlipayModel):
    coin: Optional[str] = None
    level: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
    submit_time: Optional[str] = None
    vul_id: Optional[str] = None
