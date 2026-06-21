#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsExpressmanCertifyQueryModel(AlipayModel):
    expressman_open_id: Optional[str] = None
    expressman_user_id: Optional[str] = None
    jump_type: Optional[str] = None
    logistics_code: Optional[str] = None
    merchant_jump_address: Optional[str] = None
