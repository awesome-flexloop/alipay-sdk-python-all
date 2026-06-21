#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryOfflinelaborRegisterModifyModel(AlipayModel):
    apply_status: Optional[str] = None
    hire_time: Optional[str] = None
    out_register_id: Optional[str] = None
