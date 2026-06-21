#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainArUnsignModel(AlipayModel):
    ar_pd_code: Optional[str] = None
    request_id: Optional[str] = None
    seller_ar_no: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
    trade_source: Optional[str] = None
