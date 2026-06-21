#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QrcodeEntity import QrcodeEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosQrcodeSyncModel(AlipayModel):
    list: Optional[List[QrcodeEntity]] = None
