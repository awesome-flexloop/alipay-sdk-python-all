#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantCreditlifeRiskApplyModel(AlipayModel):
    address: Optional[str] = None
    cert_no: Optional[str] = None
    item_id: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    transaction_id: Optional[str] = None
