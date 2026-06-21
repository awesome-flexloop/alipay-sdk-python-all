#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceContactSimpleVO(AlipayModel):
    contact_email: Optional[str] = None
    contact_name: Optional[str] = None
    contact_tele: Optional[str] = None
