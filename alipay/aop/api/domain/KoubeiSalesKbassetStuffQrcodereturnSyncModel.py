#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessReturnQrcode import AccessReturnQrcode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSalesKbassetStuffQrcodereturnSyncModel(AlipayModel):
    return_qrcodes: Optional[List[AccessReturnQrcode]] = None
