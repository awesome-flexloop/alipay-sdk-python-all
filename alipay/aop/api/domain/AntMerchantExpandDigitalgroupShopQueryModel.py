#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandDigitalgroupShopQueryModel(AlipayModel):
    channel: Optional[str] = None
    channel_shop_id: Optional[str] = None
    digital_poi_id: Optional[str] = None
