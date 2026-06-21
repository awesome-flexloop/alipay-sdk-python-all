#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobHealthcertApplyModel(AlipayModel):
    certify_return_url: Optional[str] = None
    city_code: Optional[str] = None
    fail_return_url: Optional[str] = None
    jump_type: Optional[str] = None
