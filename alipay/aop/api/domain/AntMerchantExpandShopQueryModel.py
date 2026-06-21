#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopQueryModel(AlipayModel):
    address_version: Optional[str] = None
    biz_source: Optional[str] = None
    ip_role_id: Optional[str] = None
    need_industry_info: Optional[str] = None
    need_industry_license: Optional[str] = None
    need_recommend: Optional[str] = None
    shop_id: Optional[str] = None
    shop_type: Optional[str] = None
    store_id: Optional[str] = None
