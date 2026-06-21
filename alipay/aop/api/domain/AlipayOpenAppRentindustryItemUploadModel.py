#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantUploadSpuInfo import MerchantUploadSpuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppRentindustryItemUploadModel(AlipayModel):
    item_sku_infos: Optional[List[MerchantUploadSpuInfo]] = None
