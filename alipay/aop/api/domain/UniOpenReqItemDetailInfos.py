#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UniOpenReqItemDetailInfos(AlipayModel):
    default_settle_target: Optional[str] = None
    default_settle_type: Optional[str] = None
    merchant_type: Optional[str] = None
    need_withdraw_platform_fee: Optional[str] = None
    sub_merchant_order_id: Optional[str] = None
    wallet_biz_product: Optional[str] = None
    wallet_biz_scene: Optional[str] = None
    wallet_template_id: Optional[str] = None
