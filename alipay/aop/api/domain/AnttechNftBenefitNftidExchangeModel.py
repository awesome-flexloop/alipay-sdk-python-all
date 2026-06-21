#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftBenefitNftidExchangeModel(AlipayModel):
    nft_id: Optional[str] = None
    req_msg_id: Optional[str] = None
    tenant_id: Optional[str] = None
