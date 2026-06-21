#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BuyerInfo import BuyerInfo
from alipay.aop.api.domain.HomeNormalApiContent import HomeNormalApiContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskMerchantRecordSyncModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_info: Optional[BuyerInfo] = None
    buyer_open_id: Optional[str] = None
    content: Optional[HomeNormalApiContent] = None
    is_alipay_user: Optional[str] = None
    is_authorize: Optional[str] = None
    msg_time: Optional[str] = None
    node_code: Optional[str] = None
