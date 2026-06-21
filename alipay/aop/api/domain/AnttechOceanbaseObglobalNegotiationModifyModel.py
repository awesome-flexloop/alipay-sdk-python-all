#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FxiaokeUpdateContractRequest import FxiaokeUpdateContractRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalNegotiationModifyModel(AlipayModel):
    fxiaoke_update_contract_request: Optional[FxiaokeUpdateContractRequest] = None
