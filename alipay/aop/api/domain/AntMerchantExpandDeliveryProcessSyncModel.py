#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AssetDeliveryProcessInfo import AssetDeliveryProcessInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandDeliveryProcessSyncModel(AlipayModel):
    asset_delivery_process_info: Optional[AssetDeliveryProcessInfo] = None
