#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommercePurchaseCancelModel(AlipayModel):
    partner_org_id: Optional[str] = None
    purchase_contract_id: Optional[str] = None
    seller_id: Optional[str] = None
