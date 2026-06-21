#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StoreExtendInfo import StoreExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdStoreBindModel(AlipayModel):
    biz_token: Optional[str] = None
    extend_info: Optional[StoreExtendInfo] = None
    principal_id: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
    user_id: Optional[str] = None
