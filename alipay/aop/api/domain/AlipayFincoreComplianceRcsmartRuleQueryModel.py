#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcsmartRuleQueryModel(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    file_id: Optional[str] = None
    request_id: Optional[str] = None
