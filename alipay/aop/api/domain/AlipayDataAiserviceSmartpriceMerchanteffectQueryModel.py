#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceSmartpriceMerchanteffectQueryModel(AlipayModel):
    app_version: Optional[str] = None
    end_time: Optional[str] = None
    merchant_id: Optional[str] = None
    scene_code: Optional[str] = None
    service_name: Optional[str] = None
    start_time: Optional[str] = None
    unit_id: Optional[str] = None
