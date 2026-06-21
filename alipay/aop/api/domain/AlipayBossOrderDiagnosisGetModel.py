#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossOrderDiagnosisGetModel(AlipayModel):
    code: Optional[str] = None
    end_time: Optional[str] = None
    find_operator: Optional[str] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
