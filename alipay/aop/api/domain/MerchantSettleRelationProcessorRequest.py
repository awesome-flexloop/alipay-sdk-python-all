#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantSettleRelationProcessorRequest(AlipayModel):
    rate: Optional[str] = None
    trans_in_account: Optional[str] = None
    trans_in_name: Optional[str] = None
