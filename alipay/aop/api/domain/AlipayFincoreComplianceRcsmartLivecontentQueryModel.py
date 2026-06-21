#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcsmartLivecontentQueryModel(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    live_audit_time_begain: Optional[str] = None
    live_audit_time_end: Optional[str] = None
    live_start_time_begain: Optional[str] = None
    live_start_time_end: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
