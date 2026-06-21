#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingSrtaNonanonymousQueryModel(AlipayModel):
    extend_params: Optional[str] = None
    mobile_sha_256: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    req_id: Optional[str] = None
    uid: Optional[str] = None
