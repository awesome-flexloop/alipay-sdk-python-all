#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEventRiskAuditModel(AlipayModel):
    out_biz_id: Optional[str] = None
    request_id: Optional[str] = None
    risk_event_code: Optional[str] = None
    risk_params: Optional[str] = None
