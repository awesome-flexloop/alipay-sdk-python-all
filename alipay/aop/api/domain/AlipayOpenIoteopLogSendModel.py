#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotEmergencyLogIndexSaveOpenMqRequest import IotEmergencyLogIndexSaveOpenMqRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIoteopLogSendModel(AlipayModel):
    code: Optional[str] = None
    cost_time: Optional[str] = None
    index_list: Optional[List[IotEmergencyLogIndexSaveOpenMqRequest]] = None
    sequence_diagram_id: Optional[str] = None
    success: Optional[str] = None
    trace_id: Optional[str] = None
