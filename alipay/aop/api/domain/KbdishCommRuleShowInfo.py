#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCommRuleShowInfo(AlipayModel):
    tag_ext_info: Optional[str] = None
    tag_name: Optional[str] = None
    tag_value: Optional[str] = None
