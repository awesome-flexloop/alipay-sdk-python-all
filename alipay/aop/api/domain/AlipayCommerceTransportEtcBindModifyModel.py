#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcBindModifyModel(AlipayModel):
    bind_agreement_no: Optional[str] = None
    binded_mobile: Optional[str] = None
    card_no: Optional[str] = None
    device_no: Optional[str] = None
