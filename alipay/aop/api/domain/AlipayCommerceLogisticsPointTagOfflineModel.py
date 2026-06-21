#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsPointTagOfflineModel(AlipayModel):
    logistics_nfc_id: Optional[str] = None
    offline_time: Optional[str] = None
    offline_type: Optional[str] = None
    sn_id: Optional[str] = None
    tenant_code: Optional[str] = None
