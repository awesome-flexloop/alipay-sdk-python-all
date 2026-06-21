#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandStoreShopserviceDeleteModel(AlipayModel):
    out_biz_no: Optional[str] = None
    shop_id: Optional[str] = None
    shop_service_id: Optional[str] = None
    sku_id: Optional[str] = None
    store_open_id: Optional[str] = None
