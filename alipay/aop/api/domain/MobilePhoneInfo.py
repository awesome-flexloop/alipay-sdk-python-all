#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MobilePhoneInfo(AlipayModel):
    city: Optional[str] = None
    mobile: Optional[str] = None
    operator_abbr: Optional[str] = None
    operator_name: Optional[str] = None
    province: Optional[str] = None
    segment_number: Optional[str] = None
    sub_operator: Optional[str] = None
    tel_code: Optional[str] = None
