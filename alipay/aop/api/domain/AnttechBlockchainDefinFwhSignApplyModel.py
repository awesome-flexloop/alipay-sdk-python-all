#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinFwhSignApplyModel(AlipayModel):
    expiry_period: Optional[str] = None
    merchant_id_number: Optional[str] = None
    merchant_id_type: Optional[str] = None
    merchant_name: Optional[str] = None
    outer_logon_id: Optional[str] = None
    product_agrt_code: Optional[str] = None
    request_no: Optional[str] = None
    sign_link_expiry_period: Optional[str] = None
