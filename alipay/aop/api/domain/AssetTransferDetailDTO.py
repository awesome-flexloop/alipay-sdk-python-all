#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetTransferDetailDTO(AlipayModel):
    amount: Optional[str] = None
    asset_id: Optional[str] = None
    biz_param: Optional[str] = None
    biz_type: Optional[str] = None
    cash: Optional[str] = None
    count: Optional[str] = None
    detail_id: Optional[str] = None
    detail_tag: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    order_id: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
