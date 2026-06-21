#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResourceUserDataVO(AlipayModel):
    profile_type: Optional[str] = None
    profile_value: Optional[str] = None
    report_date: Optional[str] = None
    user_cnt: Optional[str] = None
    user_ratio: Optional[str] = None
