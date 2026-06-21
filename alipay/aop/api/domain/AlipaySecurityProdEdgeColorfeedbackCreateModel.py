#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdEdgeColorfeedbackCreateModel(AlipayModel):
    biz_param: Optional[str] = None
    biz_token: Optional[str] = None
    sec_info: Optional[str] = None
    tinyapp_id: Optional[str] = None
    trace_id: Optional[str] = None
