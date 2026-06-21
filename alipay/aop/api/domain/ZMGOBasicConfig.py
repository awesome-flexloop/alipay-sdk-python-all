#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOBasicConfig(AlipayModel):
    biz_type: Optional[str] = None
    contact: Optional[str] = None
    isv_pid: Optional[str] = None
    merchant_custom_logo: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    template_name: Optional[str] = None
    template_no: Optional[str] = None
