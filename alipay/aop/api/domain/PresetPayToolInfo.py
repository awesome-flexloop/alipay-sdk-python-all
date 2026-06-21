#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PresetPayToolInfo(AlipayModel):
    amount: Optional[str] = None
    assert_type_code: Optional[str] = None
