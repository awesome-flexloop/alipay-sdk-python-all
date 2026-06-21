#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransferAddressInfo import TransferAddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferBusinessPartnerInfo(AlipayModel):
    business_local_name: Optional[str] = None
    business_name: Optional[str] = None
    logo: Optional[str] = None
    logo_type: Optional[str] = None
    mcc: Optional[str] = None
    operation_address: Optional[TransferAddressInfo] = None
