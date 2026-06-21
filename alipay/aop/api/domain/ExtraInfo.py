#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtraInfo(AlipayModel):
    extra_info_key: Optional[str] = None
    extra_info_value: Optional[str] = None
