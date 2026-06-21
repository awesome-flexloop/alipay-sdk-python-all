#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyMerchantSignQueryModel(AlipayModel):
    out_request_no: Optional[str] = None
    process_no: Optional[str] = None
    wallet_id: Optional[str] = None
