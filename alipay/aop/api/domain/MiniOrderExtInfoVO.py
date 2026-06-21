#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniOrderExtInfoVO(AlipayModel):
    memo: Optional[str] = None
    remark: Optional[str] = None
    remark_color_flag: Optional[str] = None
