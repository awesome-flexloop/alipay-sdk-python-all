#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TraceCodeInfo import TraceCodeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOrderItemModifyModel(AlipayModel):
    order_no: Optional[str] = None
    trace_code_infos: Optional[List[TraceCodeInfo]] = None
