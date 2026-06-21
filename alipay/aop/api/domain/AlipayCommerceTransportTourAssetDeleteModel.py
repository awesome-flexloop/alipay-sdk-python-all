#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetOutPutRequest import AssetOutPutRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTourAssetDeleteModel(AlipayModel):
    asset_out_put_list: Optional[List[AssetOutPutRequest]] = None
