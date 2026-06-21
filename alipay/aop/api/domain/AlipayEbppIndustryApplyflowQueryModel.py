#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryApplyflowQueryModel(AlipayModel):
    apply_flow_no: Optional[str] = None
    extend_field: Optional[str] = None
    out_apply_no: Optional[str] = None
