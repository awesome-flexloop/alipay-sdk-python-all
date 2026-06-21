#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AxfMerchantConfig import AxfMerchantConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardConfigModifyModel(AlipayModel):
    axf_merchant_config: Optional[AxfMerchantConfig] = None
