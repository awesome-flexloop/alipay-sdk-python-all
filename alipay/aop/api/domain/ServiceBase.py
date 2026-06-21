#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceBase(AlipayModel):
    service_carrier_url: Optional[str] = None
    service_code: Optional[str] = None
    service_logo: Optional[str] = None
    service_name: Optional[str] = None
    service_simple_desc: Optional[str] = None
    service_spec_code: Optional[str] = None
