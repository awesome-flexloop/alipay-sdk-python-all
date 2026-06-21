#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayCodecApplepayBarcodeeventNotifyModel(AlipayModel):
    barcode_identifier: Optional[str] = None
    event: Optional[str] = None
    signature: Optional[str] = None
