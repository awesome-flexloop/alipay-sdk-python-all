#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NfcDeviceInfo import NfcDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPromoActivityQueryModel(AlipayModel):
    device_list: Optional[List[NfcDeviceInfo]] = None
    out_merchant_no: Optional[str] = None
