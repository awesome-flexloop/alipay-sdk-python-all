#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpOperationAbnormalInfo(AlipayModel):
    decision_making_organ_in: Optional[str] = None
    decision_making_organ_out: Optional[str] = None
    error_reason: Optional[str] = None
    in_date: Optional[str] = None
    out_date: Optional[str] = None
    out_reason: Optional[str] = None
