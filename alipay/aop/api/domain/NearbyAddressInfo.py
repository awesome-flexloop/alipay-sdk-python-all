#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NearbyAddressInfo(AlipayModel):
    audit_status: Optional[str] = None
    certificate: Optional[str] = None
    display_status: Optional[str] = None
    fail_reason: Optional[str] = None
    poi_address: Optional[str] = None
    poi_id: Optional[str] = None
