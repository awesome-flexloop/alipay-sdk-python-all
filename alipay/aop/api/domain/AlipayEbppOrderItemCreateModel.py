#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EbppOrderItemToCreate import EbppOrderItemToCreate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppOrderItemCreateModel(AlipayModel):
    expire_at: Optional[str] = None
    item_to_create: Optional[EbppOrderItemToCreate] = None
    qrcode_required: Optional[str] = None
