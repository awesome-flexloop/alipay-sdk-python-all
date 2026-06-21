#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectTransferModel(AlipayModel):
    external_id: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    transfer_target_id: Optional[str] = None
