#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportWorldCarddataApplyModel(AlipayModel):
    biz_id: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    client_gencode_sdkversion: Optional[str] = None
    ext_info: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
