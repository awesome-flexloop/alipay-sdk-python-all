#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTamGetModel(AlipayModel):
    business_id: Optional[str] = None
    condition: Optional[str] = None
    ext_info: Optional[str] = None
    sp_aik_pub: Optional[str] = None
    sp_id: Optional[str] = None
    ta_id: Optional[str] = None
    ta_version: Optional[str] = None
