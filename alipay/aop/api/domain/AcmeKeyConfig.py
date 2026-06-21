#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcmeKeyConfig(AlipayModel):
    key_description: Optional[str] = None
    key_name: Optional[str] = None
    key_value: Optional[str] = None
