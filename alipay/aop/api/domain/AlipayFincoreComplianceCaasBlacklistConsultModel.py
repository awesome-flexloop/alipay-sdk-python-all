#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceCaasBlacklistConsultModel(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    biz_code: Optional[str] = None
    event_code: Optional[str] = None
    merchant_pid: Optional[str] = None
    org_code: Optional[str] = None
    request_id: Optional[str] = None
