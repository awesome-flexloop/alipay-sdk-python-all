#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingSrtaNanonymousQueryModel(AlipayModel):
    anonymous_mobile_sha_256_list: Optional[str] = None
    blind_mobile_sha_256: Optional[str] = None
    extend_params: Optional[str] = None
    order_amount: Optional[str] = None
    req_id: Optional[str] = None
