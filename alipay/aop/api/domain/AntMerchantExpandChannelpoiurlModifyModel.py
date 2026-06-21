#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandChannelpoiurlModifyModel(AlipayModel):
    app_status: Optional[str] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    service_type: Optional[str] = None
    shop_app_id: Optional[str] = None
    shop_id: Optional[str] = None
    url: Optional[str] = None
