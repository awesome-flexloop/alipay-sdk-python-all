#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoPreConsultModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    open_id: Optional[str] = None
    partner_id: Optional[str] = None
    phone: Optional[str] = None
    query_level: Optional[str] = None
    template_id: Optional[str] = None
