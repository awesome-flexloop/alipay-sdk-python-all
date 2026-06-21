#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BeikeAccountResponse(AlipayModel):
    change_amount: Optional[str] = None
    current_amount: Optional[str] = None
    outer_biz_no: Optional[str] = None
