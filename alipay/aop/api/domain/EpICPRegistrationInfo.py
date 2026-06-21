#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpICPRegistrationInfo(AlipayModel):
    domain_name: Optional[str] = None
    shtgsj: Optional[str] = None
    web_name: Optional[str] = None
    wzbaxkzh: Optional[str] = None
    zbdwmc: Optional[str] = None
