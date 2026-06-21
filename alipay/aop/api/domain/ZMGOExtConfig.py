#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOExtConfig(AlipayModel):
    text_content_fill_rule_id: Optional[str] = None
    text_content_fill_variable: Optional[str] = None
