#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskRiskprofileQueryModel(AlipayModel):
    request_from: Optional[str] = None
    request_id: Optional[str] = None
    risk_object: Optional[str] = None
    risk_object_value: Optional[str] = None
    risk_profile: Optional[str] = None
