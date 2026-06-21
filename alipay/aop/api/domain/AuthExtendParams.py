#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthExtendParams(AlipayModel):
    patient_cert_no: Optional[str] = None
    patient_cert_type: Optional[str] = None
    patient_name: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
