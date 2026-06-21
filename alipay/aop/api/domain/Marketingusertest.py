#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransferAddressInfo import TransferAddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Marketingusertest(AlipayModel):
    test_12: Optional[List[TransferAddressInfo]] = None
