#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResumeAttribute(AlipayModel):
    attribute_key: Optional[str] = None
    attribute_value: Optional[str] = None
