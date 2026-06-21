#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskRiskscanSingleQueryModel(AlipayModel):
    app_key: Optional[str] = None
    event_data: Optional[str] = None
    event_type: Optional[str] = None
    secret_key: Optional[str] = None
