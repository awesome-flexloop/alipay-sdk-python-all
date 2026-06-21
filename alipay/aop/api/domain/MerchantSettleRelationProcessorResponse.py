#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantSettleRelationProcessorResponse(AlipayModel):
    rate: Optional[str] = None
    trans_in_account: Optional[str] = None
    trans_in_id: Optional[str] = None
    trans_in_name: Optional[str] = None
    trans_in_type: Optional[str] = None
    trans_out_account: Optional[str] = None
    trans_out_id: Optional[str] = None
