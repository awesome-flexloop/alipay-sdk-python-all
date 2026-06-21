#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopInfoBatchqueryModel(AlipayModel):
    address_version: Optional[str] = None
    biz_source: Optional[str] = None
    ip_role_id: Optional[str] = None
    need_industry_info: Optional[str] = None
    need_industry_license: Optional[str] = None
    need_recommend: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    shop_type: Optional[str] = None
