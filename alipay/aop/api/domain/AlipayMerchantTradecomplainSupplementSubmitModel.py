#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantTradecomplainSupplementSubmitModel(AlipayModel):
    complain_event_id: Optional[str] = None
    supplement_content: Optional[str] = None
    supplement_images: Optional[str] = None
