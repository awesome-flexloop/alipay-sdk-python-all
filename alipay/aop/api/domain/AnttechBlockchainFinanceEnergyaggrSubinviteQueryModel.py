#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceEnergyaggrSubinviteQueryModel(AlipayModel):
    product_agreement_code: Optional[str] = None
    sub_invite_id: Optional[str] = None
