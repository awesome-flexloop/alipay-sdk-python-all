#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChinaMobileContractRoot import ChinaMobileContractRoot
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantJujibaovoucherVerifyModel(AlipayModel):
    contract_root: Optional[ChinaMobileContractRoot] = None
