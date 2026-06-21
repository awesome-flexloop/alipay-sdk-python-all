#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DigitalPoi import DigitalPoi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandChannelpoiCreateModel(AlipayModel):
    digital_poi: Optional[DigitalPoi] = None
    shop_ids: Optional[str] = None
