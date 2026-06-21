#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbpFundTool(AlipayModel):
    f_fee: Optional[str] = None
    f_id: Optional[str] = None
    f_type: Optional[str] = None
