#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TrustEntityInfo import TrustEntityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTvpAccountApplyModel(AlipayModel):
    apply_entity: Optional[TrustEntityInfo] = None
    product_code: Optional[str] = None
    request_no: Optional[str] = None
    scene_entity: Optional[TrustEntityInfo] = None
