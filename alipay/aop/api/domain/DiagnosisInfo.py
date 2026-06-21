#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiagnosisInfo(AlipayModel):
    decision_code: Optional[str] = None
    decision_desc: Optional[str] = None
    orgin_error_code: Optional[str] = None
    reason_code: Optional[str] = None
    reason_desc: Optional[str] = None
    time: Optional[str] = None
