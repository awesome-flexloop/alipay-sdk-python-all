#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceProvider(AlipayModel):
    avatar_url: Optional[str] = None
    out_doctor_id: Optional[str] = None
    provider_id: Optional[str] = None
    provider_type: Optional[str] = None
    service_provider_name: Optional[str] = None
