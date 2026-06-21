#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectQualificationInfo(AlipayModel):
    image_list: Optional[str] = None
    mcc_code: Optional[str] = None
