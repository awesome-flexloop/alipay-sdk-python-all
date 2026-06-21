#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenAttributeDTO(AlipayModel):
    filed_name: Optional[str] = None
    filed_value: Optional[str] = None
