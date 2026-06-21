#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcMccInfo(AlipayModel):
    mcc_code_1: Optional[str] = None
    mcc_code_2: Optional[str] = None
    mcc_name_1: Optional[str] = None
    mcc_name_2: Optional[str] = None
