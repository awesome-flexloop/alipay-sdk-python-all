#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubMerchantEnterOpenModel(AlipayModel):
    extend_fields: Optional[str] = None
    industry: Optional[str] = None
    pid: Optional[str] = None
    register_no: Optional[str] = None
    sub_m_name: Optional[str] = None
    sub_m_short_name: Optional[str] = None
