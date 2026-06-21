#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessParamsMap(AlipayModel):
    change_time: Optional[str] = None
    new_amount: Optional[str] = None
    ori_amount: Optional[str] = None
