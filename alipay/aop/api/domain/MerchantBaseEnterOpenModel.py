#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantBaseEnterOpenModel(AlipayModel):
    login_id: Optional[str] = None
    logo_info: Optional[str] = None
    m_name: Optional[str] = None
    m_short_name: Optional[str] = None
