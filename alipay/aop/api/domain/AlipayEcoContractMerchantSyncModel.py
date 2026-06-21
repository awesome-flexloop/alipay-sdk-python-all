#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantConfigRequest import MerchantConfigRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractMerchantSyncModel(AlipayModel):
    batch_no: Optional[str] = None
    merchant_configs: Optional[List[MerchantConfigRequest]] = None
    sign_platform_code: Optional[str] = None
