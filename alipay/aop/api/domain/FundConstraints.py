#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundConstraints(AlipayModel):
    deduct_account_id: Optional[str] = None
    fund_service_id: Optional[str] = None
    specified_bank_card_no: Optional[str] = None
