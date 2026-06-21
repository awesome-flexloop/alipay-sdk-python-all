#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SmartCityCommodityInfo(AlipayModel):
    affiliation: Optional[str] = None
    auth_file: Optional[str] = None
    test_detail: Optional[str] = None
    test_report: Optional[str] = None
    user_guide: Optional[str] = None
