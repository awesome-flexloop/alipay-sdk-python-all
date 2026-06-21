#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandDeliveryGoodsinfoSyncModel(AlipayModel):
    assign_item_id: Optional[str] = None
    ext_info: Optional[str] = None
    logistics_no: Optional[str] = None
    qrcodes: Optional[str] = None
    send_goods_tag: Optional[str] = None
    tag_type: Optional[str] = None
