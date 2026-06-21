#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentAssetInfo import PaymentAssetInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentFundInfo(AlipayModel):
    payee_asset_info: Optional[PaymentAssetInfo] = None
    payer_asset_info: Optional[PaymentAssetInfo] = None
