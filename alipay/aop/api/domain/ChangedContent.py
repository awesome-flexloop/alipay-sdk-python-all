#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChangedContent(AlipayModel):
    expire_deferral_after_expire_time: Optional[str] = None
    expire_deferral_sum_deferral_time: Optional[str] = None
    expire_deferral_sum_deferral_time_unit: Optional[str] = None
    expire_deferral_use_time: Optional[str] = None
