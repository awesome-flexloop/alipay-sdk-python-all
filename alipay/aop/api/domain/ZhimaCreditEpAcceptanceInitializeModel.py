#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAcceptanceInitializeModel(AlipayModel):
    device_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    merchant_return_url: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene_code: Optional[str] = None
