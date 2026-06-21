#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalReportContentSendModel(AlipayModel):
    content: Optional[str] = None
    content_type: Optional[str] = None
    encrypt_type: Optional[str] = None
    ext_params: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    report_id: Optional[str] = None
    user_id: Optional[str] = None
